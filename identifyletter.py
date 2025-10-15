import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Learning Game for Kids",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .big-letter {
        font-size: 150px;
        font-weight: bold;
        text-align: center;
        color: #FF6B6B;
        padding: 30px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 20px;
        margin: 20px 0;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        color: white;
    }
    .score-box {
        font-size: 24px;
        text-align: center;
        padding: 15px;
        background-color: #f0f2f6;
        border-radius: 10px;
        margin: 10px 0;
    }
    .stButton>button {
        width: 100%;
        font-size: 20px;
        padding: 15px;
        border-radius: 10px;
        font-weight: bold;
    }
    .feedback-correct {
        font-size: 28px;
        color: #4CAF50;
        text-align: center;
        font-weight: bold;
        padding: 20px;
        background-color: #E8F5E9;
        border-radius: 10px;
        margin: 10px 0;
    }
    .feedback-incorrect {
        font-size: 28px;
        color: #F44336;
        text-align: center;
        font-weight: bold;
        padding: 20px;
        background-color: #FFEBEE;
        border-radius: 10px;
        margin: 10px 0;
    }
    .color-box {
        width: 200px;
        height: 200px;
        margin: 20px auto;
        border-radius: 20px;
        border: 5px solid #333;
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
    }
    .shape-display {
        font-size: 120px;
        text-align: center;
        padding: 30px;
        margin: 20px 0;
    }
    .weather-display {
        font-size: 100px;
        text-align: center;
        padding: 30px;
        margin: 20px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'total_questions' not in st.session_state:
    st.session_state.total_questions = 0
if 'game_mode' not in st.session_state:
    st.session_state.game_mode = 'letters'
if 'current_item' not in st.session_state:
    st.session_state.current_item = None
if 'current_display' not in st.session_state:
    st.session_state.current_display = None
if 'show_feedback' not in st.session_state:
    st.session_state.show_feedback = False
if 'feedback_message' not in st.session_state:
    st.session_state.feedback_message = ""
if 'is_correct' not in st.session_state:
    st.session_state.is_correct = False
if 'current_options' not in st.session_state:
    st.session_state.current_options = None
if 'series_data' not in st.session_state:
    st.session_state.series_data = None

# Game data
COLORS = {
    'Red': '#FF0000',
    'Blue': '#0000FF',
    'Green': '#00FF00',
    'Yellow': '#FFFF00',
    'Orange': '#FFA500',
    'Purple': '#800080',
    'Pink': '#FFC0CB',
    'Brown': '#8B4513',
    'Black': '#000000',
    'White': '#FFFFFF'
}

SHAPES = {
    'Circle': '⭕',
    'Square': '⬛',
    'Triangle': '▲',
    'Star': '⭐',
    'Heart': '❤️',
    'Diamond': '💎',
    'Rectangle': '▬',
    'Hexagon': '⬡'
}

WEATHER = {
    'Sunny': '☀️',
    'Cloudy': '☁️',
    'Rainy': '🌧️',
    'Snowy': '❄️',
    'Stormy': '⛈️',
    'Windy': '💨',
    'Foggy': '🌫️',
    'Rainbow': '🌈'
}

# Number emojis for visual display
NUMBER_EMOJIS = {
    0: '0️⃣', 1: '1️⃣', 2: '2️⃣', 3: '3️⃣', 4: '4️⃣',
    5: '5️⃣', 6: '6️⃣', 7: '7️⃣', 8: '8️⃣', 9: '9️⃣', 10: '🔟'
}

def generate_number_sequence():
    """Generate a number sequence (ascending or descending) with a missing number."""
    sequence_type = random.choice(['ascending', 'descending'])
    step = random.choice([1, 2])  # Step size
    start = random.randint(1, 8) if step == 1 else random.randint(2, 6)
    
    if sequence_type == 'ascending':
        sequence = [start + i * step for i in range(5)]
    else:
        sequence = [start + 10 - i * step for i in range(5)]
    
    # Remove one number (not first or last to make it solvable)
    missing_index = random.randint(1, 3)
    missing_number = sequence[missing_index]
    display_sequence = sequence.copy()
    display_sequence[missing_index] = '?'
    
    return {
        'sequence': display_sequence,
        'missing_number': missing_number,
        'type': sequence_type,
        'step': step
    }

def get_random_item():
    """Get a random item based on game mode."""
    if st.session_state.game_mode == 'letters':
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        letter = random.choice(alphabet)
        # Randomly decide if it should be uppercase or lowercase
        if random.choice([True, False]):
            return letter.upper(), letter.upper()
        else:
            return letter.lower(), letter.lower()
    elif st.session_state.game_mode == 'colors':
        color_name = random.choice(list(COLORS.keys()))
        return color_name, COLORS[color_name]
    elif st.session_state.game_mode == 'shapes':
        shape_name = random.choice(list(SHAPES.keys()))
        return shape_name, SHAPES[shape_name]
    elif st.session_state.game_mode == 'weather':
        weather_name = random.choice(list(WEATHER.keys()))
        return weather_name, WEATHER[weather_name]
    elif st.session_state.game_mode == 'numbers':
        number = random.randint(0, 10)
        return str(number), NUMBER_EMOJIS.get(number, str(number))
    elif st.session_state.game_mode == 'series':
        # For series, we'll handle it differently
        return None, None

def generate_new_item():
    """Generate a new item for the game."""
    if st.session_state.game_mode == 'series':
        # Special handling for series
        st.session_state.series_data = generate_number_sequence()
        st.session_state.current_item = str(st.session_state.series_data['missing_number'])
        st.session_state.current_display = st.session_state.series_data['sequence']
        
        # Generate options around the correct answer
        correct = st.session_state.series_data['missing_number']
        options = [correct]
        for i in range(-2, 3):
            if i != 0 and correct + i > 0 and correct + i not in options:
                options.append(correct + i)
        random.shuffle(options[:5])
        st.session_state.current_options = [str(x) for x in options[:4]]
    else:
        st.session_state.current_item, st.session_state.current_display = get_random_item()
        st.session_state.series_data = None
    
    st.session_state.show_feedback = False
    st.session_state.feedback_message = ""
    
    # Generate and store options for this question
    if st.session_state.game_mode in ['colors', 'shapes', 'weather', 'numbers']:
        if st.session_state.game_mode == 'colors':
            options = list(COLORS.keys())
        elif st.session_state.game_mode == 'shapes':
            options = list(SHAPES.keys())
        elif st.session_state.game_mode == 'weather':
            options = list(WEATHER.keys())
        elif st.session_state.game_mode == 'numbers':
            options = [str(i) for i in range(0, 11)]
        
        # Shuffle and store in session state
        random.shuffle(options)
        st.session_state.current_options = options
    elif st.session_state.game_mode == 'letters':
        st.session_state.current_options = None

def check_answer(user_answer):
    """Check the user's answer."""
    if not user_answer:
        st.warning("⚠️ Please provide an answer!")
        return
    
    correct_answer = st.session_state.current_item
    
    # Case-insensitive comparison for all modes
    is_correct = correct_answer.upper() == user_answer.upper()
    
    st.session_state.total_questions += 1
    
    if is_correct:
        st.session_state.score += 1
        st.session_state.is_correct = True
        messages = [
            "🌟 Excellent! You got it right!",
            "✨ Great job! That's correct!",
            "🎉 Wonderful! You're doing amazing!",
            "⭐ Perfect! Keep up the good work!",
            "👏 Fantastic! You're doing great!"
        ]
        st.session_state.feedback_message = random.choice(messages)
    else:
        st.session_state.is_correct = False
        st.session_state.feedback_message = f"💡 Not quite! The correct answer was '{correct_answer}'. That's okay, keep practicing!"
    
    st.session_state.show_feedback = True

def reset_game():
    """Reset the game."""
    st.session_state.score = 0
    st.session_state.total_questions = 0
    st.session_state.current_item = None
    st.session_state.current_display = None
    st.session_state.current_options = None
    st.session_state.show_feedback = False
    st.session_state.feedback_message = ""

def change_game_mode(mode):
    """Change the game mode and reset."""
    st.session_state.game_mode = mode
    reset_game()

# Main app
def main():
    # Title
    st.markdown("<h1 style='text-align: center; color: #667eea;'>🎓 Learning Game for Kids 🎓</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #764ba2;'>For Kindergarten & 1st Grade</h3>", unsafe_allow_html=True)
    
    # Game mode selector
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔤 Letters", use_container_width=True, type="primary" if st.session_state.game_mode == 'letters' else "secondary"):
            change_game_mode('letters')
            st.rerun()
    
    with col2:
        if st.button("🎨 Colors", use_container_width=True, type="primary" if st.session_state.game_mode == 'colors' else "secondary"):
            change_game_mode('colors')
            st.rerun()
    
    with col3:
        if st.button("⬛ Shapes", use_container_width=True, type="primary" if st.session_state.game_mode == 'shapes' else "secondary"):
            change_game_mode('shapes')
            st.rerun()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🌤️ Weather", use_container_width=True, type="primary" if st.session_state.game_mode == 'weather' else "secondary"):
            change_game_mode('weather')
            st.rerun()
    
    with col2:
        if st.button("🔢 Numbers", use_container_width=True, type="primary" if st.session_state.game_mode == 'numbers' else "secondary"):
            change_game_mode('numbers')
            st.rerun()
    
    with col3:
        if st.button("📊 Series", use_container_width=True, type="primary" if st.session_state.game_mode == 'series' else "secondary"):
            change_game_mode('series')
            st.rerun()
    
    # Display score
    if st.session_state.total_questions > 0:
        percentage = (st.session_state.score / st.session_state.total_questions) * 100
        st.markdown(f"""
            <div class='score-box'>
                📊 Score: {st.session_state.score}/{st.session_state.total_questions} ({percentage:.0f}%)
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Generate first item if needed
    if st.session_state.current_item is None:
        generate_new_item()
    
    # Display current item based on game mode
    if not st.session_state.show_feedback:
        # Display question based on mode
        if st.session_state.game_mode == 'letters':
            st.markdown("<h2 style='text-align: center;'>What letter is this?</h2>", unsafe_allow_html=True)
            st.markdown(f"<div class='big-letter'>{st.session_state.current_display}</div>", unsafe_allow_html=True)
            
            # Text input for letters
            with st.form(key='answer_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    user_input = st.text_input("Type the letter:", max_chars=1, key='user_input', label_visibility="collapsed", placeholder="Type the letter here...")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(user_input)
                    st.rerun()
        
        elif st.session_state.game_mode == 'colors':
            st.markdown("<h2 style='text-align: center;'>What color is this?</h2>", unsafe_allow_html=True)
            st.markdown(f"<div class='color-box' style='background-color: {st.session_state.current_display};'></div>", unsafe_allow_html=True)
            
            # Multiple choice for colors - wrapped in form to prevent auto-rerun
            with st.form(key='color_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    selected = st.radio("Choose the color:", st.session_state.current_options, key='color_choice', label_visibility="collapsed")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(selected)
                    st.rerun()
        
        elif st.session_state.game_mode == 'shapes':
            st.markdown("<h2 style='text-align: center;'>What shape is this?</h2>", unsafe_allow_html=True)
            st.markdown(f"<div class='shape-display'>{st.session_state.current_display}</div>", unsafe_allow_html=True)
            
            # Multiple choice for shapes - wrapped in form to prevent auto-rerun
            with st.form(key='shape_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    selected = st.radio("Choose the shape:", st.session_state.current_options, key='shape_choice', label_visibility="collapsed")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(selected)
                    st.rerun()
        
        elif st.session_state.game_mode == 'weather':
            st.markdown("<h2 style='text-align: center;'>What weather is this?</h2>", unsafe_allow_html=True)
            st.markdown(f"<div class='weather-display'>{st.session_state.current_display}</div>", unsafe_allow_html=True)
            
            # Multiple choice for weather - wrapped in form to prevent auto-rerun
            with st.form(key='weather_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    selected = st.radio("Choose the weather:", st.session_state.current_options, key='weather_choice', label_visibility="collapsed")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(selected)
                    st.rerun()
        
        elif st.session_state.game_mode == 'numbers':
            st.markdown("<h2 style='text-align: center;'>What number is this?</h2>", unsafe_allow_html=True)
            st.markdown(f"<div class='big-letter'>{st.session_state.current_display}</div>", unsafe_allow_html=True)
            
            # Multiple choice for numbers - wrapped in form to prevent auto-rerun
            with st.form(key='number_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    selected = st.radio("Choose the number:", st.session_state.current_options, key='number_choice', label_visibility="collapsed")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(selected)
                    st.rerun()
        
        elif st.session_state.game_mode == 'series':
            st.markdown("<h2 style='text-align: center;'>Complete the Series!</h2>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; font-size: 18px;'>Find the missing number</p>", unsafe_allow_html=True)
            
            # Display the sequence
            sequence_display = ' → '.join([str(x) for x in st.session_state.current_display])
            st.markdown(f"<div class='big-letter' style='font-size: 60px;'>{sequence_display}</div>", unsafe_allow_html=True)
            
            # Multiple choice for series - wrapped in form to prevent auto-rerun
            with st.form(key='series_form'):
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    selected = st.radio("What number is missing?", st.session_state.current_options, key='series_choice', label_visibility="collapsed")
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    submit_button = st.form_submit_button("✅ Submit Answer", use_container_width=True)
                
                if submit_button:
                    check_answer(selected)
                    st.rerun()
    
    # Show feedback
    else:
        if st.session_state.is_correct:
            st.balloons()  # Show balloons for correct answer
            st.markdown(f"<div class='feedback-correct'>{st.session_state.feedback_message}</div>", unsafe_allow_html=True)
        else:
            st.snow()  # Show snow for wrong answer
            st.markdown(f"<div class='feedback-incorrect'>{st.session_state.feedback_message}</div>", unsafe_allow_html=True)
        
        # Next question button
        mode_names = {'letters': 'Letter', 'colors': 'Color', 'shapes': 'Shape', 'weather': 'Weather', 'numbers': 'Number', 'series': 'Series'}
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button(f"➡️ Next {mode_names[st.session_state.game_mode]}", use_container_width=True):
                generate_new_item()
                st.rerun()
    
    st.markdown("---")
    
    # Control buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Reset Score", use_container_width=True):
            reset_game()
            st.rerun()
    
    with col2:
        mode_names = {'letters': 'Letter', 'colors': 'Color', 'shapes': 'Shape', 'weather': 'Weather', 'numbers': 'Number', 'series': 'Question'}
        if st.button(f"🎲 New {mode_names[st.session_state.game_mode]}", use_container_width=True):
            generate_new_item()
            st.rerun()
    
    # Instructions
    with st.expander("📖 How to Play"):
        st.write("""
        **Instructions:**
        1. Choose a game mode from the buttons above
        2. Look at what's displayed on the screen
        3. For letters: Type the letter in the input box (uppercase or lowercase - both work!)
        4. For other modes: Choose from the multiple choice options
        5. Click "Submit Answer" to check if you're correct
        6. Get instant feedback and see your score
        7. Click "Next" to continue learning
        
        **Game Modes:**
        - 🔤 **Letters**: Identify uppercase and lowercase letters (A-Z)
        - 🎨 **Colors**: Learn to recognize 10 different colors
        - ⬛ **Shapes**: Identify various geometric shapes
        - 🌤️ **Weather**: Learn about different weather types
        - 🔢 **Numbers**: Identify numbers from 0 to 10
        - 📊 **Series**: Complete number sequences (ascending & descending patterns)
        
        **Series Mode - Pattern Recognition:**
        The series mode helps develop logical thinking and pattern recognition skills.
        You'll see a sequence of numbers with one missing - find the pattern and complete it!
        - Look for ascending patterns (1, 2, 3, ?, 5)
        - Look for descending patterns (10, 8, 6, ?, 2)
        - Numbers can increase or decrease by 1 or 2
        
        **Tips:**
        - Keep practicing to improve your score
        - Try all the different game modes
        - Series mode uses logic-based pattern recognition
        - Have fun learning! 📚
        """)
    
    # Footer
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #888;'>Made with ❤️ for young learners</p>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
