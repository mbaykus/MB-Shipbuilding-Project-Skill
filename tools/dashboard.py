"""Local schedule dashboard. Open the HTML and print to PDF, or export XLSX."""
import argparse
from html import escape
from io import BytesIO
from pathlib import Path

if __package__:
    from .cpm import calculate, read
    from .progress import progress
else:
    from cpm import calculate, read
    from progress import progress


def report(network, quantities=None, critical=False):
    plan = calculate(network)
    summary = [('Hull / Tekne', plan['hull']), ('Cutoff / Kesim', plan['cutoff']),
               ('Baseline / Baz plan', plan['baseline']), ('Scope / Program', plan['scope']),
               ('Finish / Bitiş', plan['finish']), ('Critical / Kritik', len(plan['critical']))]
    if 'deadline_variance_calendar_days' in plan:
        summary.append(('± days / gün', plan['deadline_variance_calendar_days']))
    if quantities is not None:
        q = progress(quantities)
        if any(q[k] != plan[k] for k in ('hull', 'baseline', 'cutoff')):
            raise ValueError('Different hull, baseline or cutoff')
        summary.extend([('Progress scope / İlerleme kapsamı', q['scope']),
                        ('Plan %', q['planned_pct']), ('Actual / Gerçek %', q['physical_pct']),
                        ('Coverage / Kapsam %', q['coverage_pct']), ('Δ pp / puan', q['variance_pp'])])
    titles = {i['id']: i['title'] for i in network['items']}
    rows = []
    for a in sorted(plan['activities'], key=lambda a: (a['ES'], a['id'])):
        if critical and a['total_float']:
            continue
        rows.append([a['id'], titles[a['id']], a['early_start'], a['early_finish'],
                     a['total_float'], a['ES'], a['EF']])
    return summary, rows, max(1, plan['workdays'])


HEAD = ['ID', 'Activity / İş', 'Start / Başlangıç', 'End / Bitiş', 'Float / Bolluk']
NOTE = ('Zero float = critical · ◆ milestone · working days · TBD = missing · + variance = late (calendar days)'
        ' / Sıfır bolluk = kritik · ◆ kilometre taşı · iş günü · TBD = eksik · + sapma = gecikme (takvim günü)')


def dashboard(summary, rows, span):
    def safe(x):
        return escape(str(x if x is not None else 'TBD'))
    html = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>MB · Schedule / İş programı</title><style>
body{font:15px system-ui;color:#11324b;margin:4%;max-width:1300px}
h1{font-size:23px;border-top:6px solid #00847d;padding-top:14px}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:6px}
div{background:#edf5f7;padding:10px;overflow-wrap:anywhere}b{display:block;font-size:18px}
main{overflow:auto}table{border-collapse:collapse;width:100%;min-width:720px}
td,th{text-align:left;padding:9px;border-bottom:1px solid #ccdce1;overflow-wrap:anywhere}
th{background:#153951;color:white}td:last-child{width:32%;overflow:hidden;background:#f1f6f8;padding:0 10px}
i{display:block;border-top:9px solid;min-width:2px}p{font-size:12px}
@page{size:A4 landscape;margin:12mm}
@media print{body{margin:0;font-size:12px;print-color-adjust:exact;-webkit-print-color-adjust:exact}
main{overflow:visible}tr,div{break-inside:avoid}th{color:#153951;background:#dae9ed}}
</style><h1>MB &nbsp; / &nbsp; Schedule review · İş programı</h1><section>"""
    for k, v in summary:
        html += f'<div>{k}<b>{safe(v)}</b></div>'
    html += f'</section><p>{NOTE}</p><main><table><thead><tr>'
    html += ''.join(f'<th>{h}</th>' for h in HEAD + [f'Gantt · {span} d / gün'])
    html += '</tr></thead><tbody>'
    for row in rows:
        start, end = row[-2:]
        color = '#ae3922' if row[4] == 0 else '#00756c'
        bar = (f'<i style="width:{100*(end-start)/span}%"></i>' if end > start else '◆')
        html += '<tr>' + ''.join(f'<td>{safe(x)}</td>' for x in row[:5])
        html += f'<td style="color:{color}"><span style="display:block;width:100%;transform:translateX({100*start/span}%)">{bar}</span></td></tr>'
    return (html + '</tbody></table></main>').encode()


def excel(summary, rows, span):
    import xlsxwriter
    stream = BytesIO()
    with xlsxwriter.Workbook(stream, {'in_memory': True, 'strings_to_formulas': False,
                                      'strings_to_urls': False}) as book:
        head = book.add_format({'bg_color':'#153951','font_color':'white','bold':True})
        normal = book.add_format({'bg_color':'#EAF6F6','text_wrap':True})
        red = book.add_format({'bg_color':'#FCE8DB','text_wrap':True})
        for name, headers, data, widths in [
            ('MB', ['Metric / Gösterge','Value / Değer'], summary + [('Key / Açıklama', NOTE)], [42,65]),
            ('Gantt', HEAD + ['ES','EF'], rows, [18,38,22,20,20,10,10])]:
            sheet = book.add_worksheet(name)
            sheet.hide_gridlines(2)
            sheet.freeze_panes(1, 1)
            sheet.write_row(0, 0, headers, head)
            for col, width in enumerate(widths):
                sheet.set_column(col, col, width)
            for i, row in enumerate(data, 1):
                sheet.set_row(i, 68 if row[0]=='Key / Açıklama' else 33)
                sheet.write_row(i, 0, ['TBD' if v is None else v for v in row],
                                red if name=='Gantt' and row[4]==0 else normal)
            if name=='Gantt':
                sheet.autofilter(0,0,len(rows),6)
                step = (span+59)//60
                sheet.set_column(7,7+(span-1)//step,7)
                for col, day in enumerate(range(0,span,step),7):
                    sheet.write(0,col,f'D{day+1}',head)
                    for i, row in enumerate(rows,1):
                        a,b = row[-2:]
                        if a == b and day <= max(0,a-1) < day+step:
                            sheet.write(i,col,'◆',red if not row[4] else normal)
                        elif a < day+step and b > day:
                            sheet.write(i,col,'■',red if not row[4] else normal)
    return stream.getvalue()


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('schedule', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--progress', type=Path)
    p.add_argument('--critical', action='store_true')
    args = p.parse_args()
    try:
        render = {'.html':dashboard,'.xlsx':excel}[args.output.suffix.lower()]
        content = render(*report(read(args.schedule), read(args.progress) if args.progress else None,
                                 args.critical))
        with args.output.open('xb') as f:
            f.write(content)
    except (OSError, ImportError, ValueError, KeyError, TypeError) as exc:
        p.error(str(exc))
