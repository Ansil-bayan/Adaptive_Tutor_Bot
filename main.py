from flask import Flask, request, render_template, session, redirect, url_for
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

app = Flask(__name__)
app.secret_key = os.urandom(24)

def generate_problem(subject, difficulty="easy"):
    prompt = f"Generate an {difficulty} level {subject} problem. Provide only the problem statement."
    response = model.generate_content(prompt)
    return response.text

def evaluate_answer(problem, user_answer):
    prompt = f"Problem: {problem}\nUser Answer: {user_answer}\nIs the user's answer correct? Respond with 'Yes' or 'No'. If incorrect, also suggest the core concept the user might be struggling with (e.g., Algebra, Stoichiometry) in a separate sentence."
    response = model.generate_content(prompt)
    return response.text

def get_hint(problem, concept_explained=None):
    if concept_explained:
        prompt = f"The user is struggling with the concept of {concept_explained}. Explain this concept in a different way or provide a link to a helpful video/resource, related to the problem: {problem}"
    else:
        prompt = f"Provide a hint for the following problem: {problem}"
    response = model.generate_content(prompt)
    return response.text


@app.route('/', methods=['GET', 'POST'])
def index():
    if 'subject' not in session:
        session['subject'] = None
        session['user_proficiency'] = 0
        session['weak_spots'] = {}

    subject = session.get('subject')
    user_proficiency = session.get('user_proficiency', 0)
    weak_spots = session.get('weak_spots', {})
    problem = None
    evaluation_result = None
    hint_text = None

    if request.method == 'POST':
        if 'select_subject' in request.form:
            session['subject'] = request.form['subject'].strip()
            session['user_proficiency'] = 0
            session['weak_spots'] = {}
            return redirect(url_for('index'))
        
        elif 'user_answer' in request.form:
            user_answer = request.form['user_answer'].strip()
            current_problem = request.form['current_problem'] # Need to pass this from HTML

            evaluation_result = evaluate_answer(current_problem, user_answer)
            
            if "Yes" in evaluation_result: # Simple check for correctness
                session['user_proficiency'] += 1
                # Logic for reducing weak spot count if problem related to it and answered correctly
                # This would require more sophisticated tracking of problem topics
            else:
                session['user_proficiency'] = max(0, session['user_proficiency'] - 1)
                # Attempt to extract weak spot from evaluation or prompt for manual input
                identified_concept = None
                if "No." in evaluation_result:
                    lines = evaluation_result.split('.')
                    for line in lines:
                        if "struggling with" in line.lower():
                            try:
                                identified_concept = line.split("struggling with ", 1)[1].split(".")[0].strip()
                                if identified_concept:
                                    weak_spots[identified_concept] = weak_spots.get(identified_concept, 0) + 1
                            except IndexError:
                                pass 
                session['weak_spots'] = weak_spots # Update session

        elif 'get_hint' in request.form:
            current_problem = request.form['current_problem'] # Need to pass this from HTML
            concept_struggled_with = request.form.get('concept_struggled_with', '').strip()
            hint_text = get_hint(current_problem, concept_struggled_with if concept_struggled_with else None)
        
        elif 'new_problem' in request.form:
            # Just re-render with a new problem
            pass

    # Problem generation logic
    subject = session.get('subject')
    if subject:
        difficulty_levels = ["easy", "medium", "hard"]
        current_difficulty_idx = max(0, min(len(difficulty_levels) - 1, session['user_proficiency'] // 2))
        difficulty = difficulty_levels[current_difficulty_idx]

        # Focus on weak spots if any and proficiency is low
        if weak_spots and session['user_proficiency'] < 5:
            most_common_weak_spot = max(weak_spots, key=weak_spots.get)
            problem_prompt = f"{subject} focusing on {most_common_weak_spot}"
            print(f"DEBUG: Focusing on weak spot: {most_common_weak_spot}") # For debugging
        else:
            problem_prompt = subject

        problem = generate_problem(problem_prompt, difficulty)

    return render_template('index.html', 
                           subject=subject, 
                           problem=problem, 
                           evaluation_result=evaluation_result, 
                           hint_text=hint_text,
                           user_proficiency=session.get('user_proficiency'),
                           weak_spots=session.get('weak_spots')
                          )


if __name__ == '__main__':
    app.run(debug=True)
