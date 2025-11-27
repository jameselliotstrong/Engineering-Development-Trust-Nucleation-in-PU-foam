#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 22 21:55:20 2025

@author: James
"""

import matplotlib.pyplot as plt
import numpy as np

def plot_pu_nucleation_curves():
    print("--- PU Foam Nucleation: Valid Operating Curves ---")
    print("Enter the Mixture/Tank Pressures you want to compare (in Bar).")
    print("Example: 2, 5, 10, 20")
    user_input = input("Enter Pressures (Bar): ")
    
    try:
        # Convert input string into a list of floats and sort them
        # We sort descending so we can plot the longest lines first (background)
        # and shorter lines on top.
        tank_pressures_bar = sorted([float(x.strip()) for x in user_input.split(',')], reverse=True)
    except ValueError:
        print("Invalid input. Please enter numbers separated by commas.")
        return

    # --- 1. Define Constants ---
    rho_mix = 1100  # Density of PU Mixture (kg/m^3)
    
    # Geometry (for RPM calculation on top axis)
    rod_diameter = 10 / 1000        # 0.01 m
    blade_length = 39.5 / 1000      # 0.0395 m
    radius = (rod_diameter / 2) + blade_length  # 0.0445 m
    print(radius)

    # --- 2. Plotting ---
    plt.figure(figsize=(12, 8))
    
    # Use a colormap
    colors = plt.cm.plasma(np.linspace(0, 0.85, len(tank_pressures_bar)))

    for i, P_tank_bar in enumerate(tank_pressures_bar):
        P_tank_pa = P_tank_bar * 100000
        
        # --- Calculate the Maximum Velocity ---
        # The curve stops when Delta P = P_tank (Vacuum limit)
        # P_tank = 0.5 * rho * v_max^2  ->  v_max = sqrt(2 * P_tank / rho)
        v_max = np.sqrt(2 * P_tank_pa / rho_mix)
        
        # Create velocity range for this specific pressure setting
        velocity = np.linspace(0, v_max, 100)
        
        # Calculate Pressure Difference
        delta_P_pa = 0.5 * rho_mix * velocity**2
        delta_P_bar = delta_P_pa / 100000
        
        # Plot the line
        # We use 'zorder' to ensure shorter lines (lower pressure) are drawn ON TOP of longer lines
        # so you can see where the lower pressures stop.
        plt.plot(velocity, delta_P_bar, 
                 linewidth=4, 
                 color=colors[i], 
                 label=f'{P_tank_bar} Bar Mixture',
                 zorder=i+10)
        
        # Add a marker at the end of the curve to show the limit
        plt.plot(velocity[-1], delta_P_bar[-1], 'o', color='black', markersize=6, zorder=i+20)

    # --- 3. Formatting ---
    plt.title(f'Nucleation Potential: Pressure Difference vs. Velocity\n(Curves stop at Vacuum Limit)', fontsize=15)
    plt.xlabel('Blade Tip Velocity [m/s]', fontsize=12)
    plt.ylabel('Pressure Difference ($\Delta P$) [Bar]', fontsize=12)
    
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend(fontsize=12, title="Mixture Pressure Limit")
    
    # Add Secondary Axis for RPM
    def v2rpm(v):
        return (v / (2 * np.pi * radius)) * 60
    def rpm2v(rpm):
        return (rpm * 2 * np.pi * radius) / 60
        
    secax = plt.gca().secondary_xaxis('top', functions=(v2rpm, rpm2v))
    secax.set_xlabel('Mixing Speed [RPM]', fontsize=12)

    plt.tight_layout()
    plt.show()

plot_pu_nucleation_curves()