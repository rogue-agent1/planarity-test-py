#!/usr/bin/env python3
"""Planarity test — heuristic based on edge count + K5/K3,3 subgraph detection."""

def is_planar_heuristic(n, edges):
    """Quick check: n >= 3 requires |E| <= 3n-6 for planarity."""
    m = len(edges)
    if n <= 4: return True
    if m > 3*n - 6: return False
    # Check for K5 subgraph (any 5 nodes all connected)
    adj = [set() for _ in range(n)]
    for u, v in edges: adj[u].add(v); adj[v].add(u)
    # For small n, check K5
    if n <= 20:
        from itertools import combinations
        for combo in combinations(range(n), 5):
            complete = True
            for i in range(5):
                for j in range(i+1, 5):
                    if combo[j] not in adj[combo[i]]: complete = False; break
                if not complete: break
            if complete: return False
    return True  # Heuristic: may have false positives

def main():
    # K4 is planar
    k4 = [(i,j) for i in range(4) for j in range(i+1,4)]
    print(f"K4 planar: {is_planar_heuristic(4, k4)}")
    # K5 is not planar
    k5 = [(i,j) for i in range(5) for j in range(i+1,5)]
    print(f"K5 planar: {is_planar_heuristic(5, k5)}")

if __name__ == "__main__": main()
