import io

def report_rows(bank, results):
    return [dict(question=q['question'], answer=r['answer'], score=r['score'],
                 feedback=r['feedback'], suggested=q['answer'], source=q['source_id'],
                 evidence=q['quote']) for q,r in zip(bank,results)]


def csv_report(rows):
    import csv
    output = io.StringIO()
    fields = ['question','answer','score','feedback','suggested','source','evidence']
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({k: ("'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v)
                         for k,v in row.items()})
    return output.getvalue().encode('utf-8-sig')


def retry_questions(bank, results):
    return [q for q,r in zip(bank,results) if r['score'] < 2]
