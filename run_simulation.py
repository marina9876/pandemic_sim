import matplotlib.pyplot as plt
from simulator import PandemicSimulator

sim = PandemicSimulator(icu_beds=100,vaccines_per_day=0)

DAYS = 120

for _ in range(DAYS):
    sim.step()

# Plot results
plt.figure(figsize=(10, 6))
for state, values in sim.history.items():
    plt.plot(values, label=state)

plt.xlabel("Days")
plt.ylabel("Number of People")
plt.title("Pandemic Simulation (SEAIRD)")
plt.legend()
plt.grid()
plt.show()
