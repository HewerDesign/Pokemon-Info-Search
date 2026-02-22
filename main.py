# Build a custom website using an API that you find interesting.
# ©2026 Ash Hewerdine, hewerDesign.

# Using Pokebase to access pokeapi. Pokebase includes auto caching, which fulfills a requirement of usage.

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import requests
import io
import pokebase as pb


def fetch_pokemon():
    name = entry.get().strip().lower()
    if not name:
        messagebox.showwarning("Input Error", "Please enter a Pokémon name.")
        return

    try:
        pokemon = pb.pokemon(name)

        # Force API load and detect invalid Pokémon
        if not hasattr(pokemon, "id"):
            raise ValueError("not found")

    except ValueError:
        messagebox.showerror("Not Found", f"Pokémon '{name}' not found.")
        return

    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred:\n{e}")
        return

    # Clear previous results
    for widget in result_frame.winfo_children():
        widget.destroy()

    # Title
    title = tk.Label(result_frame, text=pokemon.name.capitalize(), font=("Arial", 20, "bold"))
    title.pack(pady=5)

    # Sprite
    sprite_url = pokemon.sprites.front_default
    if sprite_url:
        try:
            response = requests.get(sprite_url)
            img = Image.open(io.BytesIO(response.content)).resize((150, 150))
            sprite_img = ImageTk.PhotoImage(img)
            sprite_label = tk.Label(result_frame, image=sprite_img)
            sprite_label.image = sprite_img
            sprite_label.pack()
        except:
            pass

    # Basic Info
    basic = (
        f"ID: {pokemon.id}\n"
        f"Height: {pokemon.height}\n"
        f"Weight: {pokemon.weight}\n"
    )
    tk.Label(result_frame, text="Basic Info", font=("Arial", 14, "bold")).pack(anchor="w")
    tk.Label(result_frame, text=basic).pack(anchor="w")

    # Types
    tk.Label(result_frame, text="Types", font=("Arial", 14, "bold")).pack(anchor="w")
    for t in pokemon.types:
        tk.Label(result_frame, text=f"- {t.type.name.capitalize()}").pack(anchor="w")

    # Abilities
    tk.Label(result_frame, text="Abilities", font=("Arial", 14, "bold")).pack(anchor="w")
    for ability in pokemon.abilities:
        name = ability.ability.name.replace("-", " ").title()
        hidden = " (Hidden)" if ability.is_hidden else ""
        tk.Label(result_frame, text=f"- {name}{hidden}").pack(anchor="w")

    # Stats
    tk.Label(result_frame, text="Base Stats", font=("Arial", 14, "bold")).pack(anchor="w")
    for stat in pokemon.stats:
        stat_name = stat.stat.name.replace("-", " ").title()
        tk.Label(result_frame, text=f"- {stat_name}: {stat.base_stat}").pack(anchor="w")

    # # Moves
    # tk.Label(result_frame, text="Moves", font=("Arial", 14, "bold")).pack(anchor="w")
    # for move in pokemon.moves:
    #     move_name = move.move.name.replace("-", " ").title()
    #     tk.Label(result_frame, text=f"- {move_name}").pack(anchor="w")

    # Species Info
    species = pb.pokemon_species(pokemon.id)
    tk.Label(result_frame, text="Species Info", font=("Arial", 14, "bold")).pack(anchor="w")
    tk.Label(result_frame, text=f"Color: {species.color.name}").pack(anchor="w")
    tk.Label(result_frame, text=f"Shape: {species.shape.name}").pack(anchor="w")
    habitat = species.habitat.name if species.habitat else "Unknown"
    tk.Label(result_frame, text=f"Habitat: {habitat}").pack(anchor="w")
    tk.Label(result_frame, text=f"Generation: {species.generation.name}").pack(anchor="w")

    # Flavor Text
    tk.Label(result_frame, text="Further Info:", font=("Arial", 14, "bold")).pack(anchor="w")
    for entry_text in species.flavor_text_entries:
        if entry_text.language.name == "en":
            flavor = entry_text.flavor_text.replace("\n", " ").replace("\f", " ")
            tk.Label(result_frame, text=flavor, wraplength=400, justify="left").pack(anchor="w")
            break


# Main window
root = tk.Tk()
root.title("Pokémon Info")
root.geometry("500x800")

# Input frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

label = tk.Label(input_frame, text="Enter a Pokémon name to see information about them:")
label.pack()

entry = tk.Entry(input_frame, font=("Arial", 14), width=20)
entry.pack(side="left", padx=5)

search_button = tk.Button(input_frame, text="Search Pokémon", font=("Arial", 12), command=fetch_pokemon)
search_button.pack(side="left")

# Scrollable result area
canvas = tk.Canvas(root)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

result_frame = scrollable_frame

root.mainloop()
