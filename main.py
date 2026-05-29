from dotenv import load_dotenv
load_dotenv()

# Specifichiamo la cartella 'handlers', poi il file, poi la funzione corretta
from handlers.handler_guess_game import play_game_test

play_game_test()