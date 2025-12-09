"""
Sound Manager for the Zombie Shooter
Handles all sound effects and music
"""
import pygame
import os


class SoundManager:
    """Manages all game sounds and music"""

    def __init__(self):
        # Initialize mixer with better quality
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)

        # Sound channels for better control
        self.shoot_channel = pygame.mixer.Channel(0)
        self.hit_channel = pygame.mixer.Channel(1)
        self.death_channel = pygame.mixer.Channel(2)
        self.ambient_channel = pygame.mixer.Channel(3)

        # Generate procedural sounds
        self.sounds = {}
        self._generate_sounds()

        # Volume settings
        self.master_volume = 0.7
        self.sfx_volume = 0.8
        self.music_volume = 0.5

    def _generate_sounds(self):
        """Generate simple procedural sound effects"""
        # Since we can't load audio files, we'll create simple beeps
        # In a real game, you'd load WAV/OGG files here

        # Shoot sound - high pitch beep
        self.sounds['shoot'] = self._create_sound(frequency=800, duration=0.1)

        # Hit sound - mid pitch
        self.sounds['hit'] = self._create_sound(frequency=400, duration=0.15)

        # Zombie death - low pitch
        self.sounds['zombie_death'] = self._create_sound(frequency=200, duration=0.3)

        # Player hurt - harsh sound
        self.sounds['player_hurt'] = self._create_sound(frequency=150, duration=0.2)

        # Purchase sound - pleasant chime
        self.sounds['purchase'] = self._create_sound(frequency=1000, duration=0.2)

        # Level up / wave complete
        self.sounds['levelup'] = self._create_sound(frequency=1200, duration=0.4)

        # Coin pickup
        self.sounds['coin'] = self._create_sound(frequency=1500, duration=0.1)

    def _create_sound(self, frequency=440, duration=0.5, volume=0.5):
        """Create a simple tone as a pygame Sound object"""
        sample_rate = 22050
        n_samples = int(round(duration * sample_rate))

        # Generate a simple sine wave
        import math
        import array

        # Create array of samples
        buf = array.array('h')  # 16-bit signed integers
        max_amplitude = 32767
        amplitude = int(max_amplitude * volume)

        for i in range(n_samples):
            # Sine wave formula
            value = int(amplitude * math.sin(2.0 * math.pi * frequency * i / sample_rate))
            buf.append(value)

        # Convert to pygame Sound
        sound = pygame.sndarray.make_sound(buf)
        return sound

    def play_sound(self, sound_name, volume_multiplier=1.0):
        """Play a sound effect"""
        if sound_name in self.sounds:
            sound = self.sounds[sound_name]
            sound.set_volume(self.master_volume * self.sfx_volume * volume_multiplier)
            sound.play()

    def play_shoot(self):
        """Play shooting sound"""
        self.play_sound('shoot', 0.3)

    def play_hit(self):
        """Play hit sound"""
        self.play_sound('hit', 0.5)

    def play_zombie_death(self):
        """Play zombie death sound"""
        self.play_sound('zombie_death', 0.6)

    def play_player_hurt(self):
        """Play player hurt sound"""
        self.play_sound('player_hurt', 0.7)

    def play_purchase(self):
        """Play purchase sound"""
        self.play_sound('purchase', 0.5)

    def play_levelup(self):
        """Play level up sound"""
        self.play_sound('levelup', 0.6)

    def play_coin(self):
        """Play coin pickup sound"""
        self.play_sound('coin', 0.4)

    def set_master_volume(self, volume):
        """Set master volume (0.0 to 1.0)"""
        self.master_volume = max(0.0, min(1.0, volume))

    def stop_all(self):
        """Stop all sounds"""
        pygame.mixer.stop()
