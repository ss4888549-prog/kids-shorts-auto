
import os
import random
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS

WIDTH = 1080
HEIGHT = 1920

def create_short():
    os.makedirs("output", exist_ok=True)

    story = [
        "Ek din chhota sa bandar jungle mein ghoom raha tha.",
        "Tabhi use ek chamakta hua laal seb mila!",
        "Bandar ne seb uthaya aur khushi se uchhalne laga.",
        "Lekin seb ke andar ek chhota sa surprise tha!",
        "Jungle ke sab animals hansne lage!"
    ]

    colors = [
        (255, 190, 80),
        (100, 200, 255),
        (120, 230, 150),
        (255, 130, 180),
        (180, 140, 255)
    ]

    frames = []

    for i, text in enumerate(story):
        img = Image.new("RGB", (WIDTH, HEIGHT), colors[i])
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                65
            )
        except:
            font = ImageFont.load_default()

        draw.text((100, 400), "🐵", font=font, fill="white")
        draw.text((100, 900), text, font=font, fill="white",
                  stroke_width=3, stroke_fill="black")

        frames.append(img)

    frames[0].save(
        "output/kids_story.gif",
        save_all=True,
        append_images=frames[1:],
        duration=2500,
        loop=0
    )

    voice = " ".join(story)
    tts = gTTS(text=voice, lang="hi")
    tts.save("output/voice.mp3")

    print("Kids Short generated successfully!")

if __name__ == "__main__":
    create_short()
