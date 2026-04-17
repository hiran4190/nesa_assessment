# Flight Routes System

Django app modelling airports as a binary tree with distances.

## Setup
```bash
pip install django
python manage.py migrate
python manage.py seed_tree   # loads the tree from image
python manage.py runserver
```

## Features
- CRUD airports (code, parent, distance, position)
- Q1: Find any airport → shows path & cumulative distance from root
- Q2: All airports ranked by total distance from root
- Q3: Shortest path & distance between any two airports (LCA algorithm)

## Tree Structure (nodes A–T, skipping I & O)
A(root) → B(20km), C(30km)
B → H(15km), J(25km)
C → K(22km), L(35km)
H → M(8km), N(9km)
J → P(14km), Q(16km)
K → R(19km), S(21km)
L → T(23km)
