"""Public preview of the ECE Viva Assistant; no remote AI or database."""
import streamlit as st
from demo import demo_bank, demo_grade
from reports import report_rows, csv_report, retry_questions

st.set_page_config(page_title='ECE Viva Assistant', page_icon='📘')
st.title('ECE Viva Assistant')
st.caption('Cloud preview · ECE practice')
st.info('This preview uses five built-in questions and keyword-based feedback. PDF/PPTX uploads and AI grading are available in the original local version, not in this preview.')

if 'history' not in st.session_state:
    st.session_state.history = []
if 'quiz' not in st.session_state:
    st.session_state.quiz = None


def start(bank):
    st.session_state.quiz = dict(bank=bank, results=[], index=0, saved=False)


def show_report(rows, key):
    for i, row in enumerate(rows, 1):
        with st.expander(f'{i}. {row["question"]} · {row["score"]}/2'):
            st.write('Your answer:', row['answer'] or '(Skipped)')
            st.write(row['feedback'])
            st.write('Suggested answer:', row['suggested'])
            st.write('Reference:', row['evidence'])
    st.download_button('Download results (CSV)', csv_report(rows), 'viva_results.csv', 'text/csv', key=key)

page = st.radio('Section', ['Practice', 'History', 'About'], horizontal=True)
if page == 'Practice':
    quiz = st.session_state.quiz
    if quiz is None:
        st.write('Try five microprocessor questions. Each answer is worth up to two practice marks.')
        if st.button('Start demo viva', type='primary'):
            start(demo_bank())
            st.rerun()
    else:
        bank, results, index = quiz['bank'], quiz['results'], quiz['index']
        if index < len(bank):
            q = bank[index]
            st.progress(index / len(bank), text=f'Question {index+1} of {len(bank)}')
            st.subheader(q['question'])
            if len(results) == index:
                with st.form(f'answer_{index}'):
                    answer = st.text_area('Your answer', height=120)
                    submitted = st.form_submit_button('Check answer', type='primary')
                if submitted:
                    if not answer.strip():
                        st.warning('Please enter an answer.')
                    else:
                        score, feedback = demo_grade(q, answer)
                        results.append(dict(answer=answer.strip(), score=score, feedback=feedback))
                        st.rerun()
                if st.button('Skip and review answer'):
                    results.append(dict(answer='', score=0, feedback='Skipped. Review the reference.'))
                    st.rerun()
            else:
                r = results[index]
                st.metric('Practice score', f'{r["score"]}/2')
                st.write(r['feedback'])
                st.write('Suggested answer:', q['answer'])
                st.write('Reference:', q['quote'])
                if st.button('Finish viva' if index+1 == len(bank) else 'Next question', type='primary'):
                    quiz['index'] += 1
                    st.rerun()
        else:
            rows = report_rows(bank, results)
            if not quiz['saved']:
                st.session_state.history.append(rows)
                quiz['saved'] = True
            st.success('Practice complete')
            st.metric('Total practice score', f'{sum(r["score"] for r in rows)}/{2*len(bank)}')
            show_report(rows, 'current_report')
            weak = retry_questions(bank, results)
            if weak and st.button('Retry weak questions'):
                start(weak)
                st.rerun()
            if st.button('Start a new demo'):
                start(demo_bank())
                st.rerun()
elif page == 'History':
    st.header('Practice history')
    st.caption('History is private to this browser session and is not saved permanently.')
    sessions = st.session_state.history
    if sessions:
        i = st.selectbox('Review session', range(len(sessions)), format_func=lambda n: f'Session {n+1}')
        show_report(sessions[i], 'history_report')
    else:
        st.write('No completed sessions yet.')
else:
    st.header('About the preview')
    st.write('This is a limited demonstration of the ECE Viva Assistant project. Keyword matching is not reliable semantic assessment and may accept wrong answers. Scores are for practice only.')
    st.write('The original desktop version uses Python, Streamlit, document extraction, Ollama and SQLite. This online preview runs without AI or a shared database.')
