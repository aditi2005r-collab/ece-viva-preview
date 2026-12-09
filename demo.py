"""A small, hand-specified demo bank; no AI is needed to run this mode."""
import re

FACTS = [
    ('What does IRQ stand for?', 'Interrupt Request', 'IRQ stands for Interrupt Request.', ['interrupt request']),
    ('What is the purpose of a program counter?', 'It holds an instruction address used for program execution.', 'The program counter holds an instruction address used for program execution.', ['instruction', 'address']),
    ('What does a stack pointer identify?', 'The top of the stack.', 'A stack pointer identifies the top of the stack.', ['top', 'stack']),
    ('What does GPIO stand for?', 'General-purpose input/output.', 'GPIO stands for general-purpose input/output.', ['general purpose', 'input', 'output']),
    ('What operation does LSL perform?', 'Logical shift left.', 'LSL performs a logical shift left.', ['logical', 'shift', 'left']),
]

def demo_bank():
    return [dict(question=q,answer=a,quote=s,source_text=s,source_id=i,keywords=k)
            for i,(q,a,s,k) in enumerate(FACTS,1)]

def demo_grade(q,answer):
    # This intentionally simple matcher is not a semantic examiner.
    text = re.sub(r'[^a-z0-9]+',' ',answer.lower()).strip()
    hits = sum(bool(re.search(r'\b'+re.escape(k)+r'\b',text)) for k in q['keywords'])
    score = 2 if hits == len(q['keywords']) else 1 if hits else 0
    return score, ['No expected keywords matched. Review the reference.',
                   'Some expected keywords matched. Review the full answer.',
                   'Expected keywords matched. Compare your explanation with the reference.'][score]
