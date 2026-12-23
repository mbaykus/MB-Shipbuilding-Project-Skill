"""Read-only tracker source review and mapped XLSX preview."""
import argparse
from collections import defaultdict
from decimal import Decimal, DecimalException, localcontext
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import posixpath
import re
import sys
from xml.etree import ElementTree as ET
from zipfile import BadZipFile
from zlib import error as ZipError

if __package__:
    from . import block_progress as bp, risks
    from .wbs import canonical
else:
    import block_progress as bp
    import risks
    from wbs import canonical

ROOT = Path(__file__).resolve().parents[1]
spec = spec_from_file_location('mb_form', ROOT/'skills/mb-shipbuilding-project-skill/intake.py')
form = module_from_spec(spec)
spec.loader.exec_module(form)
known = risks.known
HEADERS = {
    'Project':'Hull ID|Report date',
    'Sources':'Source ID|Report|Content|Updated by role|Frequency days|Last data date|Location|Authoritative|Target',
    'Mapping':'Source ID|Sheet|Header row|Source column|Target field|Stage|Transform',
}
MAX_ROWS = 100000
LIMIT = 32 * 1024**2


def age(row, cutoff):
    raw = row['Last data date']
    freq = row['Frequency days']
    try:
        stamp = bp.parse_day(raw)
        elapsed = (cutoff - stamp).days
        if elapsed < 0:
            return 'Future date / gelecek tarih'
        if re.fullmatch('[0-9]{1,7}',freq) and int(freq)>0:
            return 'Stale / eski veri' if elapsed>int(freq) else 'Current / güncel'
    except ValueError:
        pass
    return 'Unknown freshness / güncelliği bilinmiyor · Last data date YYYY-MM-DD, Frequency days > 0'


def catalog(root, hull=None):
    if root.is_symlink():
        raise ValueError('Tracker: regular directory / normal klasör gerekli')
    data=bp.tables(root/'DATA-SOURCES.md',HEADERS)
    if len(data['Project'])!=1:
        raise ValueError('Project: one hull / tek tekne gerekli')
    vessel,stamp=data['Project'][0]
    if not known(vessel) or (hull and canonical(vessel)!=canonical(hull)):
        raise ValueError('Project Hull ID: confirm hull / tekneyi doğrulayın')
    if list(root.glob('00-*.md')):
        risks.charter(root,vessel)
    try:
        cutoff=bp.parse_day(stamp)
    except ValueError:
        raise ValueError('Project Report date: use YYYY-MM-DD / YYYY-MM-DD girin') from None
    sources={}
    for raw in data['Sources']:
        key=canonical(raw[0])
        if not known(key) or key in sources:
            raise ValueError(f'Source ID {raw[0]}: unique ID required / benzersiz kod gerekli')
        row=dict(zip(HEADERS['Sources'].split('|'),raw))
        row['status']=age(row,cutoff)
        sources[key]=row
    return vessel,stamp,sources,data['Mapping']


class ExcelCell(str):
    # Retain XLSX type and diagnostics until the mapping selects columns.
    def __new__(cls, text, numeric, formula, error):
        cell = super().__new__(cls, text)
        cell.numeric = numeric
        cell.cached = formula and bool(text)
        cell.error = error
        return cell


def workbook(path, selected):
    if (path.suffix.lower()!='.xlsx' or path.is_symlink() or not path.is_file()
            or path.stat().st_size>LIMIT):
        raise ValueError('Local .xlsx only, up to 32 MiB / En çok 32 MiB yerel .xlsx gerekli')
    with form.workbook_xml(path) as (names,xml):
        if any(n.lower().startswith('xl/macrosheets/') for n in names):
            raise ValueError('Macro sheet / Makro sayfası')
        book=xml('xl/workbook.xml')
        props=book.find('{*}workbookPr')
        epoch=props is not None and props.get('date1904') in ('1','true')
        links={r.get('Id'):posixpath.normpath(posixpath.join('xl',r.get('Target'))).lstrip('/')
               for r in xml('xl/_rels/workbook.xml.rels') if r.get('TargetMode')!='External'
               and r.get('Type','').endswith('/worksheet')}
        strings=[]
        if 'xl/sharedStrings.xml' in names:
            strings=[''.join(t.text or '' for t in si.findall('.//{*}t'))
                     for si in xml('xl/sharedStrings.xml')]
        sheets={}
        rid='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
        remaining=LIMIT
        for sheet in book.findall('.//{*}sheet'):
            name=sheet.get('name')
            if name not in selected:
                continue
            if name in sheets or sheet.get('state','visible')!='visible':
                raise ValueError(f'{name}: unique visible sheet / benzersiz görünür sayfa')
            rows=sheets[name]={}
            tree=xml(links[sheet.get(rid)])
            for index,line in enumerate(tree.findall('.//{*}sheetData/{*}row'),1):
                n=int(line.get('r',index))
                if not 0<n<=MAX_ROWS or n in rows:
                    raise ValueError(f'{name} row {n}: unique rows 1–{MAX_ROWS} / benzersiz satır gerekli')
                row=rows[n]={}
                for cell in line.findall('{*}c'):
                    address=cell.get('r','')
                    match=re.fullmatch('([A-Z]{1,3})([1-9][0-9]{0,5})',address)
                    if not match or int(match[2])!=n or match[1] in row:
                        raise ValueError(f'{name}!{address}: unique A1 cell / benzersiz A1 hücresi')
                    kind=cell.get('t','n')
                    raw=cell.findtext('{*}v','')
                    loc=f'{name}!{address}'
                    formula=cell.find('{*}f') is not None
                    error=''
                    if kind=='s' and raw:
                        if not raw.isdigit() or int(raw)>=len(strings):
                            raise ValueError(loc+' · bad string index / geçersiz metin dizini')
                        raw=strings[int(raw)]
                    elif kind=='inlineStr':
                        raw=''.join(t.text or '' for t in cell.findall('.//{*}t'))
                    elif kind not in ('str','n','d','b','s'):
                        error=f'{loc} · Cell error / Hücre hatası {raw}'
                        raw=''
                    remaining-=len(raw)
                    if remaining<0:
                        raise ValueError('Expanded text exceeds 32 MiB / Metin sınırı aşıldı')
                    if formula and not raw.strip() and not error:
                        error=loc+' · Missing cache / formül sonucu eksik'
                    row[match[1]]=ExcelCell(raw.strip(),kind=='n',formula,error)
        return sheets,epoch


def columns(target):
    if target in ('Blocks','Progress'):
        return bp.HEADERS[target].split('|')
    path=next((ROOT/'templates/nb-tracker').glob(target+'-*.md'))
    return next(risks.cells(x) for x in path.read_text(encoding='utf-8').splitlines()
                if x.startswith('| ID |'))


DATE_FIELDS = {'Baseline start','Baseline finish','Revised start','Revised finish','Actual start',
               'Actual finish','Updated','Due','Promised arrival','Required on site','Build due',
               'Build complete','Shipped','ETA','Received','Released','Latest order','Order date'}
NUMERIC = {'Reported %','Accepted %','Tonnes (t)','Inspection days','Lead days','Impact','Probability'}


def comparison_key(field,value):
    if field in NUMERIC:
        try:
            return bp.number(value,field)
        except ValueError:
            pass  # Preserve non-numeric markers and invalid tracker text.
    return value


def excel_number(raw):
    if not re.fullmatch(r'[0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?',raw):
        raise ValueError
    value=Decimal(raw)
    if not -324 <= value.adjusted() <= 308:
        raise ValueError
    with localcontext() as ctx:
        ctx.prec=12
        return bp.formatted(+value).replace(',','.')


def transform(raw,field,mode,epoch,loc,issues):
    if not known(raw):
        return ''
    try:
        if mode=='date':
            if getattr(raw,'numeric',False):
                raw=excel_number(raw)
            if re.fullmatch(r'[0-9]{1,7}\.[0-9]+',raw):
                raw=raw.split('.')[0]
                issues.append(f'{loc} · Date only / Yalnız tarih')
            return form.excel_date(raw,epoch)
        if field in ('Reported %','Accepted %') and bp.not_applicable(raw):
            return raw
        if mode=='x100' or field in NUMERIC:
            if getattr(raw,'numeric',False):
                raw=excel_number(raw)
                if field=='Tonnes (t)' and re.fullmatch(r'[0-9]+[.][0-9]{3}',raw):
                    raw+='0'
            elif re.fullmatch(r'[1-9][0-9]{0,2}[.,][0-9]{3}',raw):
                issues.append(f'{loc} {raw} · Check decimal separator / Ondalık ayırıcıyı doğrulayın')
            value=bp.number(raw,field)
            if mode=='x100':
                value*=100
            if (field.endswith('%') and value>100 or field=='Tonnes (t)' and not value
                    or field in ('Inspection days','Lead days','Impact','Probability') and value!=int(value)
                    or field in ('Impact','Probability') and not 1<=value<=5):
                raise ValueError
            return bp.formatted(value).replace(',','.') if mode=='x100' else raw
        return raw
    except (ValueError,OverflowError,DecimalException):
        expected='YYYY-MM-DD or Excel serial / Excel seri tarihi' if mode=='date' else 'plain number / sade sayı'
        issues.append(f'{loc} {field} · {expected}')
        return ''


class MappedValue(str):
    # Keep cell provenance through wide-to-long conversion and sheet merges.
    def __new__(cls, text, address):
        value=super().__new__(cls,text)
        value.address=address
        return value


def mapped_rows(sheet,rows,maps,target,epoch,issues,errors,summaries,details):
    block=target=='BLOCK-PROGRESS'
    fields=columns('Blocks')+columns('Progress') if block else columns(target)
    numbers={m[2] for m in maps}
    if len(numbers)!=1 or not re.fullmatch('[1-9][0-9]{0,5}',maps[0][2]):
        raise ValueError(f'{sheet} Header row: one positive integer / tek pozitif tam sayı')
    start=int(maps[0][2])
    header=rows.get(start,{})
    if not any(header.values()):
        issues.append(f'{sheet}!{start} · Missing header / Başlık yok')
    available={col for row in rows.values() for col in row}
    used=set()
    bindings={}
    stages={}
    for _,_,_,src,field,stage,mode in maps:
        loc=f'{sheet}!{start} {src} → {field}'
        field=next((k for k in fields if canonical(k)==canonical(field)),None)
        if field in ('Block','Stage','ID') and (stage or mode!='none'):
            raise ValueError(f'{loc}: identity requires none and blank Stage / kimlik için none ve boş kademe')
        if not field or mode not in ('none','date','x100') or (stage and (not block or field in columns('Blocks'))):
            raise ValueError(f'{loc}: check field, stage and none/x100/date / alan, kademe ve dönüşümü doğrulayın')
        stage_key=canonical(stage)
        if field.endswith('%') and not stage_key and any(m[4]==field and m[5] for m in maps):
            raise ValueError(f'{loc}: ambiguous stage / belirsiz kademe')
        key=(field,stage_key)
        if key in bindings:
            raise ValueError(f'{loc} {stage}: duplicate target / yinelenen hedef')
        matches=[k for k,v in header.items() if v and canonical(v)==canonical(src)]
        if not matches and src.upper() in available:
            matches=[src.upper()]
        if len(matches)!=1:
            issues.append(loc+' · Missing or ambiguous column / Sütun yok veya belirsiz')
            continue
        col=matches[0]
        if stage_key:
            stages.setdefault(stage_key,stage)
        bindings[key]=(col,mode)
        used.add(col)
    for col in sorted(used):
        cells=[row[col] for n,row in rows.items() if n>start and col in row]
        label=f'{sheet}!{col}'
        if not any(cells):
            issues.append(label+' · Empty column / Boş sütun')
        elif not header.get(col):
            issues.append(label+' · Blank header, mapped by letter / başlık boş, harfle eşlendi')
        errors.extend(c.error for c in cells if c.error)
        count=sum(c.cached for c in cells)
        if count:
            summaries.append(f'Cached formula results at last save / {label} · {count} hücre · '
                             'formül sonucu, dosyanın son kaydedildiği hâli')
    populated={col for n,row in rows.items() if n>=start for col,c in row.items() if c or c.error}
    unmapped=[f'{sheet}!{col} {header.get(col,"")}'.rstrip() for col in sorted(populated-used)]
    if unmapped:
        details['unmapped']=unmapped
        summaries.append(f'{sheet} · Unmapped / Eşlenmedi · '+', '.join(unmapped))
    blanks=[]
    zero_dates=defaultdict(set)
    ratios=defaultdict(list)
    id_field='Block' if block else 'ID'
    if (id_field,'') not in bindings:
        issues.append(f'{sheet} · Map ID / Kimliği eşleyin · {id_field}')
        return
    if stages and ('Stage','') in bindings:
        raise ValueError(f'{sheet} Stage: choose wide or long / geniş veya uzun tablo seçin')
    if max(rows,default=0)<=start:
        issues.append(f'{sheet} · No data rows / Veri satırı yok')
        return
    for n in range(start+1,max(rows)+1):
        row=rows.get(n,{})
        ident=row.get(bindings[id_field,''][0],'')
        if block and (canonical(ident) in ('total','subtotal','grand total','toplam','ara toplam','genel toplam')
                      or re.fullmatch(r'[0-9]+\s+(blok|blocks?)',canonical(ident))):
            issues.append(f'{sheet}!{n} {ident} · Skipped subtotal / Toplam satırı atlandı')
            continue
        if not known(ident):
            blanks.append(n)
            continue
        base={}
        wide=defaultdict(dict)
        for (field,stage),(col,mode) in bindings.items():
            raw=row.get(col,'')
            loc=f'{sheet}!{col}{n}'
            if (mode=='date' or field in DATE_FIELDS) and getattr(raw,'numeric',False) and re.fullmatch(
                    r'[+-]?0+(?:[.]0+)?(?:[eE][+-]?[0-9]+)?',raw):
                zero_dates[col].add(loc)
                value=''
            else:
                target_notes=errors if mode=='date' else issues
                value=MappedValue(transform(raw,field,mode,epoch,loc,target_notes),loc)
            if field.endswith('%') and mode=='none' and value and not bp.not_applicable(value):
                ratios[col].append(bp.number(value,field))
            (wide[stage] if stage else base)[field]=value
        if not block:
            yield target,base
            continue
        if any(k in base for k in columns('Blocks')[1:]):
            yield 'Blocks',{k:v for k,v in base.items() if k in columns('Blocks')}
        progress={k:v for k,v in base.items() if k in columns('Progress')}
        if stages:
            for stage,code in stages.items():
                yield 'Progress',progress|wide[stage]|{'Stage':code}
        elif known(progress.get('Stage')):
            yield 'Progress',progress
        elif len(progress)>1 or len(base)==1:
            issues.append(f'{sheet}!{n} Stage · Map stage / Kademeyi eşleyin')
    if blanks:
        details['blank_ids']=blanks
        summaries.append(f'{sheet} · Skipped blank IDs / Kimlik boş, atlandı · {len(blanks)}'
                         f' · {blanks[0]}–{blanks[-1]}')
    for col,locations in zero_dates.items():
        details.setdefault('zero_dates',{})[col]=sorted(locations)
        summaries.append(f'{sheet}!{col} · {len(locations)} · Zero dates left blank / Sıfır tarihler boş bırakıldı')
    for col,values in ratios.items():
        if values and max(values)<=1:
            issues.append(f'{sheet}!{col} · Possible fraction, select x100 / oran olabilir, x100 seçin')


def identity(table,row):
    fields={'Blocks':['Block'],'Progress':['Block','Stage']}.get(table,['ID'])
    return tuple(canonical(row[k]) for k in fields)


def current(root,table,hull):
    if table in ('Blocks','Progress'):
        path=root/'BLOCK-PROGRESS.md'
        if not path.exists() and not path.is_symlink():
            return
        data=bp.tables(path)
        if len(data['Project'])!=1 or canonical(data['Project'][0][0])!=canonical(hull):
            raise ValueError('BLOCK-PROGRESS Hull ID: check hull / tekneyi kontrol edin')
        for values in data[table]:
            row=dict(zip(columns(table),values))
            yield row,row.get('Updated') or data['Project'][0][1]
    elif list(root.glob(table+'-*.md')):
        for row in risks.register(root,int(table)):
            yield row,row.get('Updated','')


def markdown(entries):
    # Quote literal cells and disable HTML, links and embedded line breaks.
    def line(values):
        return '| '+' | '.join(str(v).replace('\n',' ').replace('\r',' ').replace('|',r'\|')
                                .replace('<','&lt;').replace('>','&gt;').replace('[','&#91;')
                                for v in values)+' |'
    result=['Draft, not saved / Taslak, kaydedilmedi']
    for (source,table),rows in entries.items():
        fields=columns(table)
        result.extend(['',line([source,table]).strip('| '),'',line(fields),'|'+'---|'*len(fields)])
        result.extend(line(r.get(k,'') for k in fields) for r in rows)
    return '\n'.join(result)


def check_dates(table, row, label, issues):
    pairs = {'Progress':[('Baseline start','Baseline finish'),('Revised start','Revised finish'),
                         ('Actual start','Actual finish')],
             '04':[('Order date','Shipped'),('Shipped','Received'),('Received','Released')]}
    for start,finish in pairs.get(table,[]):
        if not known(row.get(start)) or not known(row.get(finish)):
            continue
        try:
            if bp.parse_day(row[finish]) < bp.parse_day(row[start]):
                issues.append(f'{label} {getattr(row[finish],"address","")} {finish} before start / {start} öncesinde')
        except ValueError:
            issues.append(f'{label} {getattr(row[start],"address","")} {getattr(row[finish],"address","")} {start}, {finish} · Expected / Beklenen YYYY-MM-DD')


def preview(root, requests=()):
    hull,stamp,sources,maps=catalog(root)
    issues,conflicts=[],[]
    errors,summaries=[],[]
    details=[]
    tables=defaultdict(list)
    batches=defaultdict(list)
    observations=defaultdict(list)
    seen=set()
    for entry in maps:
        if canonical(entry[0]) not in sources:
            raise ValueError(f'{entry[0]} Mapping Source ID: use listed ID / kayıtlı kimlik gerekli')
    for source in sources.values():
        if canonical(source['Authoritative']) not in ('yes','no'):
            issues.append(source['Source ID']+' Authoritative: Yes/No / Yetkiyi belirtin')
    for name,path in requests:
        key=canonical(name)
        if key not in sources or key in seen:
            raise ValueError(f'{name} Source ID: unique listed ID / benzersiz kayıtlı kod gerekli')
        seen.add(key)
        source=sources[key]
        sid=source['Source ID']
        target=source['Target'].upper()
        if target not in ('00','04','BLOCK-PROGRESS'):
            raise ValueError(f'{sid} Target: use / kullanın 00, 04, BLOCK-PROGRESS')
        groups=defaultdict(list)
        for entry in maps:
            if canonical(entry[0])==key:
                groups[entry[1]].append(entry)
        if not groups:
            issues.append(sid+' · No mapping / Eşleme yok')
        notes,cell_errors,cached=[],[],[]
        try:
            sheets,epoch=workbook(Path(path),groups)
        except (BadZipFile,ZipError,ET.ParseError,ValueError,KeyError,TypeError,AttributeError,
                OSError,RuntimeError,OverflowError,EOFError,LookupError) as exc:
            raise ValueError(f'{sid} File: readable local .xlsx required / geçerli yerel .xlsx gerekli · {exc}') from None
        grouped=defaultdict(list)
        for sheet,bindings in groups.items():
            ids=set()
            if sheet not in sheets:
                notes.append(f'{sheet} · Missing sheet / Sayfa yok')
                continue
            detail=dict(source=sid,sheet=sheet)
            details.append(detail)
            for table,values in mapped_rows(sheet,sheets[sheet],bindings,target,epoch,notes,cell_errors,cached,detail):
                ident=identity(table,values)
                if (table,ident) in ids:
                    raise ValueError(f'{sid} {sheet} {table} {"/".join(ident)}: duplicate ID / yinelenen kimlik')
                ids.add((table,ident))
                grouped[table,ident].append(values)
                observations[table,ident].append((sid,source['Last data date'],source['Authoritative'],values,sheet))
        for (table,ident),parts in grouped.items():
            row={}
            for field in columns(table):
                present=[part[field] for part in parts if known(part.get(field))]
                # Identity was already matched canonically. Never resolve a disagreement by sheet order.
                if field not in ('Block','Stage','ID') and len({comparison_key(field,v) for v in present})>1:
                    row[field]=''
                else:
                    row[field]=present[0] if present else ''
            check_dates(table,row,f'{sid} {"/".join(ident)}',errors)
            tables[table].append(row)
            batches[sid,table].append(row)
        errors.extend(f'{sid} · {msg}' for msg in cell_errors)
        summaries.extend(f'{sid} · {msg}' for msg in cached)
        issues.extend(f'{sid} · {msg}' for msg in notes)
    for table in tables:
        existing=set()
        for row,day in current(root,table,hull):
            ident=identity(table,row)
            if ident in existing:
                raise ValueError(f'{table} {ident}: duplicate ID / yinelenen kimlik')
            existing.add(ident)
            if (table,ident) in observations:
                observations[table,ident].append(('Tracker / Kayıt',day,'?',row,''))
    for (table,ident),records in observations.items():
        if len(records)<2:
            continue
        for field in columns(table):
            if field in ('ID','Block','Stage'):
                continue
            values=[dict(source=s,date=d,authority=a,value=r[field],sheet=sheet,
                         address=getattr(r[field],'address',''))
                    for s,d,a,r,sheet in records if known(r.get(field))]
            if len({comparison_key(field,v['value']) for v in values})>1:
                conflicts.append(dict(table=table,id='/'.join(ident),field=field,values=values))
    return dict(hull=hull,date=stamp,sources=list(sources.values()),issues=errors+issues+summaries,
                issue_details=details,conflicts=conflicts,tables=dict(tables),markdown=markdown(batches) if requests else '')


def render(data):
    lines=[data['hull']+' · '+data['date']]
    for row in data['sources']:
        lines.append(' · '.join(row[k] or '—' for k in ('Source ID','Report','Last data date','status')))
    if not data['sources']:
        lines.append('No sources / Kaynak yok')
    for item in data['conflicts']:
        values=' | '.join(f"{v['source']} {v['address'] or v['sheet']} ({v['date'] or '—'}, {v['authority']}) {v['value']}"
                          for v in item['values'])
        lines.append(f"Conflict / Çelişki · {item['table']} {item['id']} {item['field']} · {values}")
    lines.extend(data['issues'])
    lines.append(data['markdown'])
    return '\n'.join(lines)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tracker',type=Path)
    parser.add_argument('--preview',nargs=2,action='append',default=[],metavar=('SOURCE','XLSX'))
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    try:
        result=preview(args.tracker,args.preview)
        print(json.dumps(result,ensure_ascii=False,indent=2) if args.json else render(result))
    except (ValueError,OSError,ArithmeticError,KeyError) as exc:
        parser.error(f'Check DATA-SOURCES and XLSX / Kaynak tablosu ve Excel dosyasını doğrulayın · {exc}')
