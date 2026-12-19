# TouristGPT - Multi-Objective Optimization (Starter)
# Goal: Balance 3 objectives at the same time
# 1. Maximize economic benefit / tourist satisfaction
# 2. Minimize environmental damage / overcrowding
# 3. Maximize benefit to local communities

import numpy as np
import random

# Example: 3 sites
# Each solution = how many tourists to send to each site
# [tourists_site_A, tourists_site_B, tourists_site_C]

capacity = np.array([500, 300, 200])
# Economic benefit per tourist at each site (Naira, illustrative)
economic_benefit = np.array([5000, 8000, 6000])
# Environmental cost per tourist (higher = more damage)
env_cost = np.array([0.5, 0.3, 0.8])
# Community benefit score per tourist (0-1)
community_benefit = np.array([0.6, 0.9, 0.7])

def evaluate(solution):
    solution = np.array(solution)
    # Objective 1: Maximize economic benefit (we return negative for minimization)
    f1 = -np.sum(solution * economic_benefit)
    # Objective 2: Minimize environmental damage + overcrowding penalty
    overcrowding = np.sum(np.maximum(0, solution - capacity) * 100)
    f2 = np.sum(solution * env_cost) + overcrowding
    # Objective 3: Maximize community benefit (negative for minimization)
    f3 = -np.sum(solution * community_benefit)
    return [f1, f2, f3]

# Simple random search to show Pareto idea
# Next step: Replace with NSGA-II using pymoo or DEAP
best_solutions = []
for _ in range(1000):
    # Random allocation, total 600 tourists
    alloc = np.random.dirichlet([1, 1, 1]) * 600
    scores = evaluate(alloc)
    best_solutions.append((alloc, scores))

# Show 5 example solutions
print("Example allocations (A, B, C) and scores [ -Economy, Env Damage, -Community ]:")
for alloc, scores in best_solutions[:5]:
    print(f"Alloc: {alloc.round(0)} | Scores: {np.array(scores).round(1)}")

print("\nNext step: Use NSGA-II to find true Pareto front")
print("Next step: Plot Pareto front - Economy vs Environment vs Community")
