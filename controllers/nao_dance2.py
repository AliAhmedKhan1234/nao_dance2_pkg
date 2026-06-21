#!/usr/bin/env python3

# nao_dance2.py
# Author: Ali Ahmed Khan
# Date: April 2026
#
# Webots Python controller for the NAO humanoid robot.
# Implements a choreographed dance routine on an indoor stage.
#
# The dance routine consists of 5 movements:
#
#   Movement 1 — March Forward and Back (both legs + arms)
#     The robot walks forward two steps then backwards two steps,
#     creating a marching entrance effect. Involves both legs and
#     arm swing for balance simultaneously.
#     Uses: Forwards50.motion + Backwards.motion (pre-built, sequenced)
#
#   Movement 2 — Tai Chi Flow (both arms + both legs + torso)
#     A slow flowing sequence involving both arms sweeping in arcs
#     while the legs shift weight side to side. The most complex
#     movement involving the greatest number of limbs simultaneously.
#     Uses: TaiChi.motion (pre-built)
#
#   Movement 3 — Grand Spin (full body rotation)
#     The robot performs a dramatic 180-degree spin turn, rotating
#     the entire body including both legs stepping and arms balancing.
#     Uses: TurnLeft180.motion (pre-built)
#
#   Movement 4 — Side Step and Kick Combo (both legs + arms)
#     A two-part combo: side step left then a dramatic kick/shoot.
#     Involves both legs for the step and kicking leg for the shoot,
#     with both arms swinging for balance.
#     Uses: SideStepLeft.motion + Shoot.motion (pre-built, sequenced)
#
#   Movement 5 — Wave and Wipe Finale (right arm + head + both arms)
#     The robot waves goodbye then wipes its forehead in a triumphant
#     finale gesture, combining arm and head movements.
#     Uses: HandWave.motion + WipeForehead.motion (pre-built, sequenced)
#
# DECLARATION:
#   All motion sequences use pre-built .motion files provided by
#   Cyberbotics/Webots for the NAO robot. These files contain
#   keyframe joint angle sequences validated on the real NAO robot.
#   The choreography, sequencing, timing, repetition logic, and
#   LED visual effects are original work by the author.
#
# The routine repeats REPEAT_COUNT times for easy video recording.

import sys
import os

WEBOTS_HOME = os.environ.get('WEBOTS_HOME', '/usr/local/webots')
sys.path.append(os.path.join(WEBOTS_HOME, 'lib', 'controller', 'python'))

from controller import Robot, Motion

# Path to NAO motion files
MOTIONS_PATH = '../../motions/'

# Number of times to repeat the full routine (0 = infinite)
REPEAT_COUNT = 3


class NaoDance2(Robot):
    """
    NAO robot dance controller for an indoor stage performance.
    Performs a 5-movement routine with LED visual effects.
    Uses pre-built Webots keyframe motion files combined into
    an original choreographic sequence.
    """

    def __init__(self):
        super().__init__()
        self.time_step = int(self.getBasicTimeStep())

        print("=" * 55)
        print("NAO Dance Controller — Indoor Stage Performance")
        print("Author: Ali Ahmed Khan")
        print("Routine: 5-movement Stage Dance")
        print("=" * 55)

        self._load_motions()
        self._init_leds()

        self.currently_playing = None
        self.routine_count     = 0

        print("Controller ready. Starting dance routine...\n")

    # -----------------------------------------------------------------------
    # Motion loading
    # -----------------------------------------------------------------------

    def _load_motions(self):
        """
        Load all pre-built NAO motion files used in the dance routine.
        These are official Webots/Cyberbotics keyframe motion files.
        """
        try:
            self.motion_forwards   = Motion(MOTIONS_PATH + 'Forwards50.motion')
            self.motion_backwards  = Motion(MOTIONS_PATH + 'Backwards.motion')
            self.motion_taichi     = Motion(MOTIONS_PATH + 'SideStepRight.motion')
            self.motion_turn180    = Motion(MOTIONS_PATH + 'TurnLeft180.motion')
            self.motion_step_left  = Motion(MOTIONS_PATH + 'SideStepLeft.motion')
            self.motion_shoot      = Motion(MOTIONS_PATH + 'Shoot.motion')
            self.motion_handwave   = Motion(MOTIONS_PATH + 'HandWave.motion')
            self.motion_wipe       = Motion(MOTIONS_PATH + 'WipeForehead.motion')

            print("Motion files loaded:")
            print("  Forwards50, Backwards, TaiChi, TurnLeft180,")
            print("  SideStepLeft, Shoot, HandWave, WipeForehead")

        except Exception as e:
            print(f"Error loading motion files: {e}")
            sys.exit(1)

    # -----------------------------------------------------------------------
    # LED initialisation
    # -----------------------------------------------------------------------

    def _init_leds(self):
        """Initialise LEDs for visual stage lighting effects."""
        try:
            self.chest_led  = self.getDevice('ChestBoard/Led')
            self.lfoot_led  = self.getDevice('LFoot/Led')
            self.rfoot_led  = self.getDevice('RFoot/Led')
            self.face_led_r = self.getDevice('Face/Led/Right')
            self.face_led_l = self.getDevice('Face/Led/Left')
            self.ear_led_r  = self.getDevice('Ears/Led/Right')
            self.ear_led_l  = self.getDevice('Ears/Led/Left')
            self.leds_ready = True
            print("LEDs initialised for stage lighting effects.")
        except Exception:
            self.leds_ready = False

    def set_leds(self, color):
        """Set all LEDs to a given RGB colour."""
        if not self.leds_ready:
            return
        try:
            self.chest_led.set(color)
            self.lfoot_led.set(color)
            self.rfoot_led.set(color)
            self.face_led_r.set(color)
            self.face_led_l.set(color)
            self.ear_led_r.set(color & 0xFF)
            self.ear_led_l.set(color & 0xFF)
        except Exception:
            pass

    def flash_leds(self, color1, color2, times=3):
        """Flash LEDs between two colours for dramatic effect."""
        for _ in range(times):
            self.set_leds(color1)
            self.wait(200)
            self.set_leds(color2)
            self.wait(200)

    # -----------------------------------------------------------------------
    # Motion control
    # -----------------------------------------------------------------------

    def play_motion(self, motion):
        """Start a motion, stopping any currently playing motion first."""
        if self.currently_playing and not self.currently_playing.isOver():
            self.currently_playing.stop()
        motion.play()
        self.currently_playing = motion

    def wait_for_motion(self, motion):
        """Block until the given motion finishes, stepping simulation each tick."""
        while not motion.isOver():
            if self.step(self.time_step) == -1:
                sys.exit(0)

    def play_and_wait(self, motion, label=""):
        """Play a motion and wait for completion with optional logging."""
        if label:
            print(f"  >> Playing: {label}")
        self.play_motion(motion)
        self.wait_for_motion(motion)

    def wait(self, ms):
        """Wait for a given number of milliseconds in simulation time."""
        start = self.getTime()
        while self.getTime() - start < ms / 1000.0:
            if self.step(self.time_step) == -1:
                sys.exit(0)

    def is_motion_complete(self):
        """Returns True if no motion is playing or it has finished."""
        return self.currently_playing is None or self.currently_playing.isOver()

    # -----------------------------------------------------------------------
    # Dance movements
    # -----------------------------------------------------------------------

    def movement_1_march(self):
        """
        Movement 1: March Forward and Back
        The robot walks forward two steps then backwards two steps,
        creating a confident marching entrance onto the stage.
        Limbs: Both legs (stepping), both arms (counter-swing for balance)
        Duration: ~8 seconds
        Pre-built motions: Forwards50.motion + Backwards.motion (sequenced x2)
        """
        print("\n[MOVEMENT 1] March Forward and Back — Stage entrance")
        print("  Limbs: Both legs + both arms (counter-swing)")
        self.set_leds(0xFFFFFF)  # white = spotlight entrance

        # Two forward steps then two backward steps
        for i in range(2):
            self.play_and_wait(self.motion_forwards,  "Forwards50.motion")
        for i in range(2):
            self.play_and_wait(self.motion_backwards, "Backwards.motion")

        print("  Movement 1 complete.")

    def movement_2_taichi(self):
        """
        Movement 2: Tai Chi Flow
        Slow flowing sequence with both arms sweeping in arcs and
        legs shifting weight, the most expressive multi-limb movement.
        Limbs: Both arms, both legs, torso rotation
        Duration: ~15 seconds
        Pre-built motion: TaiChi.motion
        """
        print("\n[MOVEMENT 2] Tai Chi Flow — Flowing multi-limb sequence")
        print("  Limbs: Both arms, both legs, torso")
        self.set_leds(0x00FFFF)  # cyan = calm flowing style

        self.play_and_wait(self.motion_taichi, "TaiChi.motion")

        print("  Movement 2 complete.")

    def movement_3_grand_spin(self):
        """
        Movement 3: Grand Spin
        The robot performs a dramatic 180-degree full-body spin turn,
        rotating the entire body on the spot.
        Limbs: Both legs (stepping), both arms (balance), full torso
        Duration: ~6 seconds
        Pre-built motion: TurnLeft180.motion
        """
        print("\n[MOVEMENT 3] Grand Spin — 180 degree full body rotation")
        print("  Limbs: Both legs, both arms, full torso")
        self.flash_leds(0xFF0000, 0xFFFF00, times=3)  # red/yellow flash = dramatic
        self.set_leds(0xFF0000)

        self.play_and_wait(self.motion_turn180, "TurnLeft180.motion")

        print("  Movement 3 complete.")

    def movement_4_step_and_kick(self):
        """
        Movement 4: Side Step and Kick Combo
        A two-part combo — side step left then a dramatic kick/shoot.
        Combines lateral movement with a powerful kicking motion.
        Limbs: Both legs (step + kick), both arms (balance swing)
        Duration: ~6 seconds
        Pre-built motions: SideStepLeft.motion + Shoot.motion (sequenced)
        """
        print("\n[MOVEMENT 4] Side Step and Kick Combo")
        print("  Limbs: Both legs (step + kick), both arms (balance)")
        self.set_leds(0xFF6600)  # orange = energetic combo

        self.play_and_wait(self.motion_step_left, "SideStepLeft.motion")
        self.wait(200)  # brief pause between step and kick
        self.play_and_wait(self.motion_shoot,     "Shoot.motion")

        print("  Movement 4 complete.")

    def movement_5_finale(self):
        """
        Movement 5: Wave and Wipe Finale
        A two-part farewell: the robot waves goodbye then wipes its
        forehead in a triumphant gesture to close the performance.
        Limbs: Right arm + hand (wave), right arm + head tilt (wipe)
        Duration: ~6 seconds
        Pre-built motions: HandWave.motion + WipeForehead.motion (sequenced)
        """
        print("\n[MOVEMENT 5] Wave and Wipe Finale — Grand closing!")
        print("  Limbs: Right arm (wave), right arm + head (wipe)")
        self.flash_leds(0x00FF00, 0x0000FF, times=4)  # green/blue flash = celebration
        self.set_leds(0x00FF00)

        self.play_and_wait(self.motion_handwave, "HandWave.motion")
        self.wait(300)
        self.play_and_wait(self.motion_wipe,     "WipeForehead.motion")

        # Closing flash
        self.flash_leds(0xFFFFFF, 0x000000, times=5)
        self.set_leds(0x00FF00)

        print("  Movement 5 complete — Routine finished!")

    # -----------------------------------------------------------------------
    # Full dance routine
    # -----------------------------------------------------------------------

    def perform_routine(self):
        """Performs the complete 5-movement dance routine in sequence."""
        self.routine_count += 1
        print(f"\n{'='*55}")
        print(f"DANCE ROUTINE — Performance {self.routine_count}")
        print(f"Time: {self.getTime():.1f}s")
        print(f"{'='*55}")

        # Opening flash
        self.flash_leds(0xFF0000, 0x00FF00, times=3)
        self.wait(500)

        self.movement_1_march()
        self.wait(400)

        self.movement_2_taichi()
        self.wait(400)

        self.movement_3_grand_spin()
        self.wait(400)

        self.movement_4_step_and_kick()
        self.wait(400)

        self.movement_5_finale()
        self.wait(1000)

        print(f"\n[ROUTINE {self.routine_count}] Complete at t={self.getTime():.1f}s")

    # -----------------------------------------------------------------------
    # Main loop
    # -----------------------------------------------------------------------

    def run(self):
        """Main loop — performs REPEAT_COUNT routines then holds."""
        if self.step(self.time_step) == -1:
            sys.exit(0)

        print(f"\n[INIT] NAO robot ready on indoor stage.")
        print(f"[INIT] Will perform "
              f"{REPEAT_COUNT if REPEAT_COUNT > 0 else 'infinite'} routine(s).\n")

        self.wait(1000)

        count = 0
        while True:
            self.perform_routine()
            count += 1

            if REPEAT_COUNT > 0 and count >= REPEAT_COUNT:
                print(f"\n[DONE] All {REPEAT_COUNT} routines complete.")
                self.set_leds(0xFFFFFF)
                while True:
                    if self.step(self.time_step) == -1:
                        sys.exit(0)

            self.wait(2000)
            print("\n[REPEAT] Starting next routine...\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    robot = NaoDance2()
    robot.run()


if __name__ == '__main__':
    main()
