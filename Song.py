# -*- coding: utf-8 -*-
import time


def type_lyric(line, speed=0.3):
    """Typing effect with adjustable speed"""
    for word in line.split():
        for char in word:
            print(char, end='', flush=True)
            time.sleep(speed / 3)
        print(' ', end='', flush=True)
        time.sleep(speed)
    print()


print("Music Credit to : Raveen Tharuka")
print("Mavii")
print("\nWassak Welaa Lyrics 🎶:")


def print_lyrics():
    time.sleep(1)

    type_lyric("Wassak Wela", speed=0.27)
    time.sleep(1)
    
    type_lyric("Wahina Thura...", speed=0.27)
    time.sleep(1)

    type_lyric("Man Adaree Themenawaaa...", speed=0.32)
    time.sleep(2)

    type_lyric("Husmak Welaa Oya Histhan Makaa..", speed=0.26)
    time.sleep(1.5)

    type_lyric("Mage Jeewithe Sarasuwaaa...", speed=0.27)  
    time.sleep(5)


print_lyrics() # -*- coding: utf-8 -*-
import time


def type_lyric(line, speed=0.3):
    """Typing effect with adjustable speed"""
    for word in line.split():
        for char in word:
            print(char, end='', flush=True)
            time.sleep(speed / 3)
        print(' ', end='', flush=True)
        time.sleep(speed)
    print()


print("Music Credit to : Raveen Tharuka")
print("Mavii")
print("\nWassak Welaa Lyrics 🎶:")


def print_lyrics():
    time.sleep(1)

    type_lyric("Wassak Wela", speed=0.27)
    time.sleep(1)
    
    type_lyric("Wahina Thura...", speed=0.27)
    time.sleep(1)

    type_lyric("Man Adaree Themenawaaa...", speed=0.32)
    time.sleep(2)

    type_lyric("Husmak Welaa Oya Histhan Makaa..", speed=0.26)
    time.sleep(1.5)

    type_lyric("Mage Jeewithe Sarasuwaaa...", speed=0.27)  
    time.sleep(5)


print_lyrics()
