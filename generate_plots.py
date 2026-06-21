import os
import numpy as np
import matplotlib.pyplot as plt

# Ensure images directory exists
os.makedirs("images", exist_ok=True)

# Set style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 14
})

# Color palette
C_FILL = '#818cf8'     # Indigo-400
C_LINE1 = '#4f46e5'    # Indigo-600
C_LINE2 = '#f59e0b'    # Amber-500
C_LINE3 = '#10b981'    # Emerald-500
C_BG = '#f8fafc'       # Slate-50

# ----------------------------------------------------
# Plot 4a: x in [1, 2], y in [0, ln x]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
x = np.linspace(1.0, 2.2, 200)
x_fill = np.linspace(1.0, 2.0, 200)
y_fill = np.log(x_fill)

ax.fill_between(x_fill, 0, y_fill, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(x, np.log(x), color=C_LINE1, linewidth=2, label=r'$y = \ln(x)$')
ax.axvline(x=1, color=C_LINE2, linestyle='--', label=r'$x = 1$')
ax.axvline(x=2, color=C_LINE3, linestyle='--', label=r'$x = 2$')

# Points
ax.scatter([1, 2, 2], [0, 0, np.log(2)], color='#1e293b', zorder=5)
ax.text(1, -0.05, '(1,0)', ha='center', va='top', fontsize=9)
ax.text(2, -0.05, '(2,0)', ha='center', va='top', fontsize=9)
ax.text(2.05, np.log(2), f'(2, ln 2)', ha='left', va='center', fontsize=9)

ax.set_xlim(0.8, 2.3)
ax.set_ylim(-0.1, 1.0)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 4(a) Bolgesi: $1 \\leq x \\leq 2$, $0 \\leq y \\leq \\ln(x)$')
ax.legend(loc='upper left')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru4a_bolge.png', dpi=150)
plt.close()

# ----------------------------------------------------
# Plot 4b: y in [0, 1], x in [y^2, 2-y]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
y = np.linspace(0, 1.2, 200)
y_fill = np.linspace(0, 1.0, 200)

x1_fill = y_fill**2
x2_fill = 2 - y_fill

ax.fill_betweenx(y_fill, x1_fill, x2_fill, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(y**2, y, color=C_LINE1, linewidth=2, label=r'$x = y^2 \to y = \sqrt{x}$')
ax.plot(2-y, y, color=C_LINE2, linewidth=2, label=r'$x = 2-y \to y = 2-x$')
ax.axhline(y=0, color='#64748b', linestyle=':', label=r'$y = 0$')

# Draw boundary lines or helper points
ax.scatter([0, 1, 2], [0, 1, 0], color='#1e293b', zorder=5)
ax.text(0, -0.08, '(0,0)', ha='center', va='top', fontsize=9)
ax.text(2, -0.08, '(2,0)', ha='center', va='top', fontsize=9)
ax.text(1.05, 1.05, '(1,1)', ha='left', va='bottom', fontsize=9)

# Vertical line dividing the region for dy dx
ax.axvline(x=1, color='#ef4444', linestyle=':', alpha=0.7, label=r'$x = 1$ (Bolme cizgisi)')

ax.set_xlim(-0.2, 2.3)
ax.set_ylim(-0.15, 1.3)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 4(b) Bolgesi: $0 \\leq y \\leq 1$, $y^2 \\leq x \\leq 2-y$')
ax.legend(loc='upper right')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru4b_bolge.png', dpi=150)
plt.close()

# ----------------------------------------------------
# Plot 5a: x in [0, pi], y in [x, pi]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
x = np.linspace(0, np.pi, 200)
ax.fill_between(x, x, np.pi, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(x, x, color=C_LINE1, linewidth=2, label=r'$y = x$')
ax.axhline(y=np.pi, color=C_LINE2, linewidth=2, label=r'$y = \pi$')
ax.axvline(x=0, color='#64748b', linestyle=':', label=r'$x = 0$')

ax.scatter([0, np.pi, 0], [0, np.pi, np.pi], color='#1e293b', zorder=5)
ax.text(0, -0.15, '(0,0)', ha='center', va='top', fontsize=9)
ax.text(np.pi, np.pi + 0.08, r'$(\pi,\pi)$', ha='center', va='bottom', fontsize=9)
ax.text(-0.1, np.pi, r'$(0,\pi)$', ha='right', va='center', fontsize=9)

ax.set_xlim(-0.3, np.pi + 0.3)
ax.set_ylim(-0.3, np.pi + 0.5)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 5(a) Bolgesi: $0 \\leq x \\leq \\pi$, $x \\leq y \\leq \\pi$')
ax.legend(loc='lower right')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru5a_bolge.png', dpi=150)
plt.close()

# ----------------------------------------------------
# Plot 5b: y in [0, 3], x in [sqrt(y/3), 1]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
y = np.linspace(0, 3.2, 200)
y_fill = np.linspace(0, 3.0, 200)
x1_fill = np.sqrt(y_fill/3.0)
x2_fill = np.ones_like(y_fill)

ax.fill_betweenx(y_fill, x1_fill, x2_fill, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(np.sqrt(y/3.0), y, color=C_LINE1, linewidth=2, label=r'$x = \sqrt{y/3} \to y = 3x^2$')
ax.axvline(x=1, color=C_LINE2, linewidth=2, linestyle='--', label=r'$x = 1$')
ax.axhline(y=0, color='#64748b', linestyle=':', label=r'$y = 0$')

ax.scatter([0, 1, 1], [0, 0, 3], color='#1e293b', zorder=5)
ax.text(0, -0.15, '(0,0)', ha='center', va='top', fontsize=9)
ax.text(1, -0.15, '(1,0)', ha='center', va='top', fontsize=9)
ax.text(1.05, 3.0, '(1,3)', ha='left', va='center', fontsize=9)

ax.set_xlim(-0.15, 1.2)
ax.set_ylim(-0.3, 3.5)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 5(b) Bolgesi: $0 \\leq y \\leq 3$, $\\sqrt{y/3} \\leq x \\leq 1$')
ax.legend(loc='upper left')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru5b_bolge.png', dpi=150)
plt.close()

# ----------------------------------------------------
# Plot 6a: x in [0, 1], y in [0, sqrt(1-x^2)]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
theta = np.linspace(0, np.pi/2, 200)
x_arc = np.cos(theta)
y_arc = np.sin(theta)

ax.fill_between(x_arc, 0, y_arc, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(x_arc, y_arc, color=C_LINE1, linewidth=2.5, label=r'$x^2 + y^2 = 1$ (Ceyrek cember)')
ax.axvline(x=0, color='#64748b', linestyle='-')
ax.axhline(y=0, color='#64748b', linestyle='-')

# Arrows/Indicators for polar
ax.annotate(r'$r=1$', xy=(0.5, 0.5), xytext=(0.6, 0.6),
            arrowprops=dict(arrowstyle="->", color='#334155', lw=1.5))
ax.annotate(r'$\theta \in [0, \pi/2]$', xy=(0.2, 0.05), xytext=(0.25, 0.25),
            arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.2", color='#475569'))

ax.scatter([0, 1, 0], [0, 0, 1], color='#1e293b', zorder=5)
ax.text(0.05, 0.05, '(0,0)', ha='left', va='bottom', fontsize=9)
ax.text(1, -0.08, '1', ha='center', va='top', fontsize=10, weight='bold')
ax.text(-0.08, 1, '1', ha='right', va='center', fontsize=10, weight='bold')

ax.set_xlim(-0.15, 1.25)
ax.set_ylim(-0.15, 1.25)
ax.set_aspect('equal')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 6(a) Bolgesi: $x^2 + y^2 \\leq 1$ ($x \\geq 0, y \\geq 0$)')
ax.legend(loc='upper right')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru6a_bolge.png', dpi=150)
plt.close()

# ----------------------------------------------------
# Plot 6b: y in [0, 2], x in [-sqrt(4-y^2), sqrt(4-y^2)]
# ----------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 5))
theta = np.linspace(0, np.pi, 200)
x_arc = 2 * np.cos(theta)
y_arc = 2 * np.sin(theta)

ax.fill_between(x_arc, 0, y_arc, color=C_FILL, alpha=0.2, label='Bolge (R)')
ax.plot(x_arc, y_arc, color=C_LINE1, linewidth=2.5, label=r'$x^2 + y^2 = 4$ (Yarim cember)')
ax.axhline(y=0, color='#64748b', linestyle='-')

# Indicators for polar
ax.annotate(r'$r=2$', xy=(1.0, 1.0), xytext=(1.2, 1.3),
            arrowprops=dict(arrowstyle="->", color='#334155', lw=1.5))
ax.annotate(r'$\theta \in [0, \pi]$', xy=(0.5, 0.1), xytext=(0.6, 0.4),
            arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.2", color='#475569'))

ax.scatter([0, 2, -2, 0], [0, 0, 0, 2], color='#1e293b', zorder=5)
ax.text(0, -0.15, '(0,0)', ha='center', va='top', fontsize=9)
ax.text(2, -0.15, '2', ha='center', va='top', fontsize=10, weight='bold')
ax.text(-2, -0.15, '-2', ha='center', va='top', fontsize=10, weight='bold')
ax.text(-0.08, 2.1, '2', ha='right', va='bottom', fontsize=10, weight='bold')

ax.set_xlim(-2.4, 2.4)
ax.set_ylim(-0.3, 2.5)
ax.set_aspect('equal')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Soru 6(b) Bolgesi: $x^2 + y^2 \\leq 4$ ($y \\geq 0$)')
ax.legend(loc='upper right')
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('images/soru6b_bolge.png', dpi=150)
plt.close()

print("All plots generated successfully!")
