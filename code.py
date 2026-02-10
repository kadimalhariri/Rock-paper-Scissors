import tkinter as tk
import random

# Initialize window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("1000x600")
root.configure(bg='#121212')

# Game variables
player_score = 0
computer_score = 0
game_active = False
selected_choice = None

# Colors and emojis
card_colors = {
    'rock': '#FF5252',    # Red
    'paper': '#2196F3',   # Blue
    'scissors': '#4CAF50' # Green
}

emojis = {
    'rock': '✊',
    'paper': '✋',
    'scissors': '✌️'
}

# Create main container
main_frame = tk.Frame(root, bg='#121212')
main_frame.pack(expand=True, fill=tk.BOTH, padx=40, pady=20)

# Player side
player_frame = tk.Frame(main_frame, bg='#121212', width=250)
player_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

tk.Label(player_frame, text="YOU", font=("Arial", 24, "bold"), 
        bg='#121212', fg='#2196F3').pack(pady=10)

player_score_label = tk.Label(player_frame, text="0", 
                             font=("Arial", 48, "bold"),
                             bg='#121212', fg='white')
player_score_label.pack(pady=10)

player_card = tk.Frame(player_frame, bg='#1E1E1E', width=200, height=300,
                      relief=tk.RAISED, borderwidth=5)
player_card.pack_propagate(False)
player_card.pack(pady=30)

player_display = tk.Label(player_card, text="", font=("Segoe UI Emoji", 80),
                         bg='#1E1E1E', fg='white')
player_display.pack(expand=True)

# Center area
center_frame = tk.Frame(main_frame, bg='#121212', width=400)
center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

vs_label = tk.Label(center_frame, text="VS", font=("Arial", 36, "bold"),
                   bg='#121212', fg='#FF9800')
vs_label.pack(pady=40)

result_label = tk.Label(center_frame, text="SELECT A CARD",
                       font=("Arial", 20), bg='#121212', fg='#FFC107')
result_label.pack(pady=20)

# Choice cards
choices_frame = tk.Frame(center_frame, bg='#121212')
choices_frame.pack(pady=30)

choice_cards = {}
card_frames = {}

for choice in ['rock', 'paper', 'scissors']:
    # Create card frame
    card = tk.Frame(choices_frame, bg=card_colors[choice], width=160, height=220,
                   relief=tk.RAISED, borderwidth=4)
    card.pack_propagate(False)
    card.pack(side=tk.LEFT, padx=15)
    card_frames[choice] = card
    
    # Add emoji to card
    emoji = tk.Label(card, text=emojis[choice], font=("Segoe UI Emoji", 60),
                    bg=card_colors[choice])
    emoji.pack(expand=True)
    choice_cards[choice] = emoji
    
    # Make entire card clickable
    def make_lambda(c):
        return lambda e: select_card(c)
    
    card.bind("<Button-1>", make_lambda(choice))
    emoji.bind("<Button-1>", make_lambda(choice))

# Play Again button (hidden initially)
play_again_btn = tk.Button(center_frame, text="PLAY AGAIN",
                          font=("Arial", 14, "bold"), bg='#FF9800', fg='white',
                          width=15, height=2, state=tk.DISABLED)

# Computer side
computer_frame = tk.Frame(main_frame, bg='#121212', width=250)
computer_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

tk.Label(computer_frame, text="CPU", font=("Arial", 24, "bold"),
        bg='#121212', fg='#FF5252').pack(pady=10)

computer_score_label = tk.Label(computer_frame, text="0",
                               font=("Arial", 48, "bold"),
                               bg='#121212', fg='white')
computer_score_label.pack(pady=10)

computer_card = tk.Frame(computer_frame, bg='#1E1E1E', width=200, height=300,
                        relief=tk.RAISED, borderwidth=5)
computer_card.pack_propagate(False)
computer_card.pack(pady=30)

computer_display = tk.Label(computer_card, text="", font=("Segoe UI Emoji", 80),
                           bg='#1E1E1E', fg='white')
computer_display.pack(expand=True)

# Game functions
def select_card(choice):
    global game_active, selected_choice
    
    if game_active:
        return
    
    game_active = True
    selected_choice = choice
    
    # Update player display
    player_display.config(text=emojis[choice], bg=card_colors[choice])
    player_card.config(bg=card_colors[choice])
    
    # Hide other cards
    for c, frame in card_frames.items():
        if c != choice:
            frame.pack_forget()
    
    vs_label.config(text="VS")
    result_label.config(text="CPU IS THINKING...", fg='#FFC107')
    
    # Computer's turn
    root.after(1500, computer_turn)

def computer_turn():
    global player_score, computer_score
    
    computer_choice = random.choice(['rock', 'paper', 'scissors'])
    
    # Update computer display
    computer_display.config(text=emojis[computer_choice], bg=card_colors[computer_choice])
    computer_card.config(bg=card_colors[computer_choice])
    
    # Hide remaining center card
    for frame in card_frames.values():
        frame.pack_forget()
    
    # Determine winner
    if selected_choice == computer_choice:
        result = "IT'S A TIE!"
        color = "#FFC107"
        vs_label.config(text="🤝", fg='#FFC107')
    elif (selected_choice == 'rock' and computer_choice == 'scissors') or \
         (selected_choice == 'paper' and computer_choice == 'rock') or \
         (selected_choice == 'scissors' and computer_choice == 'paper'):
        result = "YOU WIN!"
        color = "#4CAF50"
        player_score += 1
        player_score_label.config(text=str(player_score))
        vs_label.config(text="➡️🎯", fg='#4CAF50')
    else:
        result = "CPU WINS!"
        color = "#FF5252"
        computer_score += 1
        computer_score_label.config(text=str(computer_score))
        vs_label.config(text="🎯⬅️", fg='#FF5252')
    
    result_label.config(text=result, fg=color)
    
    # Show play again button
    play_again_btn.config(state=tk.NORMAL)
    play_again_btn.pack(pady=40)

def play_again():
    global game_active
    
    game_active = False
    
    # Reset displays
    player_display.config(text="", bg='#1E1E1E')
    player_card.config(bg='#1E1E1E')
    computer_display.config(text="", bg='#1E1E1E')
    computer_card.config(bg='#1E1E1E')
    
    # Reset center
    vs_label.config(text="VS", fg='#FF9800')
    result_label.config(text="SELECT A CARD", fg='#FFC107')
    
    # Hide play again button
    play_again_btn.pack_forget()
    play_again_btn.config(state=tk.DISABLED)
    
    # Show all cards again
    for choice, frame in card_frames.items():
        frame.pack(side=tk.LEFT, padx=15)

# Configure play again button
play_again_btn.config(command=play_again)

# Footer
footer = tk.Label(root, text="Click any card to begin • First to 5 wins!",
                 font=("Arial", 12), bg='#121212', fg='#666666')
footer.pack(side=tk.BOTTOM, pady=10)

root.mainloop()