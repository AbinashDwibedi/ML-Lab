"""
A Python program to create a dancing stick figure animation using Matplotlib.

This script uses numpy for calculations and matplotlib.animation for creating
a smooth, looping animation of a figure performing a dance routine.

Dependencies:
- numpy
- matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

# --- 1. Setup the Plot ---
# Create a figure and an axes for the animation.
fig, ax = plt.subplots(figsize=(6, 8))

# Set the limits and aspect ratio for a nice viewing area.
ax.set_xlim(-4, 4)
ax.set_ylim(-1, 5)
ax.set_aspect('equal')

# Hide the axes ticks and labels for a cleaner look.
ax.axis('off')

# Add a title
fig.suptitle('Groovy Stick Figure!', fontsize=16)

# --- 2. Initialize the Stick Figure Elements ---
# We create the plot objects for each body part once.
# During the animation, we will only update their data, which is very efficient.

# Head: A circle patch.
head = Circle((0, 3.5), 0.5, color='black', fill=False, lw=2)
ax.add_patch(head)

# Body: A line for the torso. The ([], []) means it has no data yet.
torso, = ax.plot([], [], 'k-', lw=3)

# Arms: Two lines.
left_arm, = ax.plot([], [], 'k-', lw=3)
right_arm, = ax.plot([], [], 'k-', lw=3)

# Legs: Two lines.
left_leg, = ax.plot([], [], 'k-', lw=3)
right_leg, = ax.plot([], [], 'k-', lw=3)

# --- 3. The Animation Logic ---

def init():
    """
    Initialization function for the animation.
    This sets the initial empty state for all the line objects.
    """
    torso.set_data([], [])
    left_arm.set_data([], [])
    right_arm.set_data([], [])
    left_leg.set_data([], [])
    right_leg.set_data([], [])
    head.center = (0, 3.5)
    return torso, left_arm, right_arm, left_leg, right_leg, head,

def update(frame):
    """
    The main animation function. This is called for each frame.
    
    Args:
        frame (int): The current frame number, provided by FuncAnimation.
    """
    # Create a time variable 't' that loops smoothly using sine.
    # This 't' will drive all the dance moves.
    t = frame * 0.1
    
    # --- Calculate new positions for each body part based on 't' ---
    
    # Body sway: The whole body moves slightly left and right.
    body_sway_x = 0.2 * np.sin(t)
    
    # Head position
    head_x = body_sway_x
    head_y = 3.5 + 0.1 * np.sin(t * 2) # Head bobs up and down
    head.center = (head_x, head_y)
    
    # Torso position
    neck_y = head_y - 0.5
    hips_y = 1.5
    torso.set_data([body_sway_x, body_sway_x], [hips_y, neck_y])
    
    # Arm dance moves
    # Arms move up and down, and in and out, opposite to each other.
    left_arm_x = [body_sway_x, -1.5 + 0.5 * np.cos(t * 2)]
    left_arm_y = [neck_y - 0.2, 2.5 + 0.8 * np.sin(t)]
    left_arm.set_data(left_arm_x, left_arm_y)
    
    right_arm_x = [body_sway_x, 1.5 - 0.5 * np.cos(t * 2)]
    right_arm_y = [neck_y - 0.2, 2.5 + 0.8 * np.sin(t + np.pi)] # (t + pi) makes it move opposite
    right_arm.set_data(right_arm_x, right_arm_y)

    # Leg dance moves
    # Legs "kick" back and forth.
    left_leg_x = [body_sway_x, body_sway_x - 1 + 0.5 * np.sin(t)]
    left_leg_y = [hips_y, -0.5]
    left_leg.set_data(left_leg_x, left_leg_y)
    
    right_leg_x = [body_sway_x, body_sway_x + 1 - 0.5 * np.sin(t)]
    right_leg_y = [hips_y, -0.5]
    right_leg.set_data(right_leg_x, right_leg_y)
    
    # Return all the modified plot objects.
    return torso, left_arm, right_arm, left_leg, right_leg, head,

# --- 4. Create and Run the Animation ---
# Create the FuncAnimation object.
# - fig: The figure to animate on.
# - update: The function to call for each frame.
# - frames: The number of frames in the animation loop.
# - init_func: The function to call to initialize the plot.
# - interval: The delay between frames in milliseconds (50ms = 20 fps).
# - blit: An optimization that redraws only the changed parts.
ani = FuncAnimation(fig, update, frames=200,
                    init_func=init, blit=True, interval=50)

# Display the animation.
plt.show()