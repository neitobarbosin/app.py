import streamlit as st
import random

st.set_page_config(page_title="Soccer Hangman", page_icon="⚽")
st.title("⚽ Soccer Hangman")

word_bank = ['Barcelona', 'Psg', 'Bayern Munchen', 'America', 'Inter', 
             'Millonarios', 'Real Madrid', 'Atletico Madrid', 'Nacional', 'Milan', 'Arsenal', 'Real Sociedad', 'Chivas']

# INICIALIZACIÓN (Solo se ejecuta una vez al principio)
if 'word' not in st.session_state:
    st.session_state.word = random.choice(word_bank)
    st.session_state.guessed_word = [' ' if c == ' ' else '_' for c in st.session_state.word]
    st.session_state.attempts = 5
    st.session_state.game_over = False
    st.session_state.used_letters = []

STAGES = [
    # 0 intentos (Perdió)
    """
      +---+

      |   |
      O   |
     /|\\  |
     / \\  |

          |
    =========""",
    # 1 intento
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |

          |
    =========""",
    # 2 intentos
    """
      +---+
      |   |
      O   |
     /|   |

          |
          |
    =========""",
    # 3 intentos
    """
      +---+

      |   |
      O   |

      |   |
          |

          |
    =========""",
    # 4 intentos
    """
      +---+
      |   |
      O   |

          |
          |
          |
    =========""",
    # 5 intentos (Inicio)
    """
      +---+

      |   |
          |

          |
          |
          |
    ========="""
]

# Dibujo y palabra actual
st.code(STAGES[st.session_state.attempts])
st.header(" ".join(st.session_state.guessed_word))
st.write(f"Used letters: {', '.join(st.session_state.used_letters)}")

if not st.session_state.game_over:
    # Usamos un formulario para que el envío sea controlado y no reste intentos de más
    with st.form(key='my_form', clear_on_submit=True):
        guess = st.text_input("Guess a letter:", max_chars=1).lower()
        submit_button = st.form_submit_button(label='Submit')

    if submit_button and guess:
        if not guess.isalpha():
            st.warning("Please enter a valid letter.")
        elif guess in st.session_state.used_letters:
            st.warning(f"You already tried '{guess}'.")
        else:
            st.session_state.used_letters.append(guess)
            
            if guess in st.session_state.word.lower():
                for i, letter in enumerate(st.session_state.word):
                    if letter.lower() == guess:
                        st.session_state.guessed_word[i] = letter
                st.success(f"Nice! '{guess}' is correct.")
            else:
                st.session_state.attempts -= 1
                st.error(f"Wrong! '{guess}' is not there.")

            # Revisar si ganó o perdió DESPUÉS de procesar la letra
            if "_" not in st.session_state.guessed_word:
                st.session_state.game_over = True
                st.balloons()
            elif st.session_state.attempts <= 0:
                st.session_state.game_over = True
            
            st.rerun()

# Mensajes finales
if st.session_state.game_over:
    if st.session_state.attempts > 0:
        st.success(f"🏆 Congratulations! It was: {st.session_state.word}")
    else:
        st.error(f"💀 Game Over! The word was: {st.session_state.word}")
    
    if st.button("Play Again"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


