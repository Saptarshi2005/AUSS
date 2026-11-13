import json, os, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#1b1f24', 'svg.fonttype': 'none'})
OUT = '/home/claude/build/figs'
man = json.load(open(f'{OUT}/manifest.json'))

def save(fig, num, slug, title, sub):
    base = os.path.join(OUT, sub, f"Fig_{num.replace('.', '-')}_{slug}")
    os.makedirs(os.path.dirname(base), exist_ok=True)
    fig.savefig(base + '.svg', bbox_inches='tight'); fig.savefig(base + '.png', dpi=360, bbox_inches='tight')
    man[num] = dict(png=base + '.png', svg=base + '.svg', title=title, land=False, w=900, h=int(900 * fig.get_size_inches()[1] / fig.get_size_inches()[0]))
    plt.close(fig); print('plot', num)

# ---- 2.4 RF attenuation in seawater (Eq. 2.8, SATCOM handbook Eq. 1.1)
eps0, mu0 = 8.854e-12, 4e-7 * np.pi
f = np.logspace(3, 10, 600); w = 2 * np.pi * f; eps = 81 * eps0
fig, ax = plt.subplots(figsize=(6.6, 3.6))
for sig, ls in ((3, '--'), (4, '-'), (5, ':')):
    a = w * np.sqrt(mu0 * eps / 2) * np.sqrt(np.sqrt(1 + (sig / (w * eps)) ** 2) - 1)
    ax.loglog(f, 8.686 * a, ls, color='#1f3a5f', lw=1.6, label=f'σ = {sig} S/m')
for fm, nm in ((137e6, 'VHF\n137 MHz'), (1621e6, 'Iridium\n1621 MHz'), (2.4e9, 'Wi-Fi\n2.4 GHz')):
    a = w_ = 2 * np.pi * fm; aa = w_ * np.sqrt(mu0 * eps / 2) * np.sqrt(np.sqrt(1 + (4 / (w_ * eps)) ** 2) - 1)
    ax.plot(fm, 8.686 * aa, 'o', color='#b42318', ms=5); ax.annotate(f'{nm}\n≈{8.686*aa:.0f} dB/m', (fm, 8.686 * aa), textcoords='offset points', xytext=(-60, 8), fontsize=7.5, color='#b42318')
    if nm.startswith('Iridium'): print('Iridium loss dB/m', 8.686 * aa, ' 100 dB in', 100 / (8.686 * aa), 'm')
ax.set_xlabel('Frequency (Hz)'); ax.set_ylabel('Attenuation (dB/m)'); ax.grid(True, which='both', alpha=0.25)
ax.set_title('Plane-wave attenuation in seawater, εr = 81 (Eq. 2.8)', fontsize=9, color='#1f3a5f'); ax.legend(fontsize=8)
save(fig, '2.4', 'rf_attenuation_seawater', 'Plane-wave RF attenuation in seawater versus frequency (computed from Eq. 2.8, σ = 3–5 S/m, εr = 81)', 'ch02')

# ---- 7.x illustrative covariance growth and collapse on GNSS fix
t = np.linspace(0, 100, 800); s = 0.5 + 0.35 * np.sqrt(t * 3)
s[t > 80] = 0.5 + 0.35 * np.sqrt(80 * 3)
fix = t > 84; s[fix] = 0.6 + 0.02 * (t[fix] - 84)
fig, ax = plt.subplots(figsize=(6.6, 3.0))
ax.plot(t, s, color='#1f3a5f', lw=1.8)
ax.axvspan(0, 72, color='#e3f2fd', alpha=0.7); ax.axvspan(72, 84, color='#fff4e5', alpha=0.9); ax.axvspan(84, 100, color='#e8f5e9', alpha=0.9)
ax.text(36, 0.4, 'submerged transit:\ndead reckoning, covariance grows', ha='center', fontsize=8)
ax.text(78, 0.4, 'ascent +\nsurface', ha='center', fontsize=8)
ax.text(92, 0.4, 'first accepted\nGNSS fix', ha='center', fontsize=8)
ax.annotate('collapse = accumulated drift\n(log the jump, §7.7)', (84, 4.5), xytext=(50, 6.3), arrowprops=dict(arrowstyle='->', color='#b42318'), fontsize=8, color='#b42318')
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel('mission time →'); ax.set_ylabel('position σ (x, y) →')
ax.set_ylim(0, 7.5); ax.set_title('ILLUSTRATIVE — qualitative behaviour, not measured data', fontsize=8.5, color='#b42318')
save(fig, '7.12', 'covariance_gnss_collapse', 'Position covariance growth across a submerged transit and its collapse on the first accepted surface GNSS fix (illustrative, not measured)', 'ch07')
json.dump(man, open(f'{OUT}/manifest.json', 'w'), indent=1)
