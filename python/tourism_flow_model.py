# TouristGPT - Spatial Tourism Dynamics Model (Starter)
# Models tourist flow between sites + carrying capacity

import numpy as np
import matplotlib.pyplot as plt

# Example: 3 tourist sites in Nigeria
# Replace with real sites: e.g. Yankari, Obudu, Zuma Rock, etc.
sites = ["Site A", "Site B", "Site C"]

# Initial tourists at each site
tourists = np.array([100.0, 50.0, 20.0])

# Carrying capacity - max tourists each site can handle sustainably
capacity = np.array([500.0, 300.0, 200.0])

# Attractiveness of each site (0 to 1)
attractiveness = np.array([0.9, 0.7, 0.5])

# Movement rate between sites (simple gravity-type flow)
# flow[i -> j] depends on attractiveness of j and crowding at i
movement_rate = 0.05

def simulate(days=100, arrival_rate=20):
    history = [tourists.copy()]
    current = tourists.copy()

    for day in range(days):
        new = current.copy()
        # New arrivals distributed by attractiveness
        arrivals = arrival_rate * attractiveness / attractiveness.sum()
        new += arrivals

        # Movement: tourists move from crowded to less crowded attractive sites
        for i in range(len(sites)):
            for j in range(len(sites)):
                if i != j:
                    # crowding pressure at i
                    crowding = current[i] / capacity[i]
                    flow = movement_rate * crowding * attractiveness[j] * current[i]
                    new[i] -= flow
                    new[j] += flow

        # Natural departure (tourists leave system)
        new = new * 0.95
        current = new
        history.append(current.copy())

    return np.array(history)

history = simulate(days=100)

# Plot results
for i, site in enumerate(sites):
    plt.plot(history[:, i], label=site)

plt.axhline(y=capacity[0], color='r', linestyle='--', alpha=0.3, label='Capacity A')
plt.xlabel("Days")
plt.ylabel("Tourists")
plt.title("TouristGPT - Spatial Tourism Dynamics (Illustrative)")
plt.legend()
plt.show()

print("Final tourists per site:", history[-1])
print("Capacity:", capacity)
print("Overcrowding ratio:", history[-1] / capacity)
