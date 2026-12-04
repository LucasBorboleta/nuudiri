#!/usr/bin/env python

"""Generator of words according to Nuudiri rules
Leandre Brault, 2014-11-23
"""

import os
import sys
import random
import copy

print()

#-- Alphabet as subset of finnish
v_set = ['a','e','i','o','u']
c_set = ['d','h','j','k','l','m','n','p','r','s','t','v']
print("v_set=", v_set)
print("c_set=", c_set)

#-- Combinations of v_set
v2a_set = ['a','o','u']
v2e_set = ['e','i']
v3_set = ["aa","oo","uu"]
v4_set = ["ee","ii"]
print("v2a_set=", v2a_set)
print("v2e_set=", v2e_set)
print("v3_set=", v3_set)
print("v4_set=", v4_set)

M1 = "M1"
M2 = "M2"
M3 = "M3"
M4 = "M4"

w1 = 40
w2 = 50
w3 = 15
w4 = 5
print("w1=", w1)
print("w2=", w2)
print("w3=", w3)
print("w4=", w4)

weighted_word_types = list()
weighted_word_types.extend([M1 for i in range(w1)])
weighted_word_types.extend([M2 for i in range(w2)])
weighted_word_types.extend([M3 for i in range(w3)])
weighted_word_types.extend([M4 for i in range(w4)])
#print weighted_word_types

def generate_M1():
    word = random.choice(c_set) + random.choice(v_set)
    return word

def generate_M2():
    v2a = random.choice(v2a_set)
    v2e = random.choice(v2e_set)
    
    if random.choice([0,1]) == 0:
        word = (random.choice(c_set) + v2a + v2e
                + random.choice(c_set) + v2e)
    else:
        word = (random.choice(c_set) + v2e + v2a
                + random.choice(c_set) + v2a)
    return word

def generate_M3():
    word = (random.choice(c_set) + random.choice(v3_set)
            + random.choice(c_set) + random.choice(v_set)
            + random.choice(c_set) + random.choice(v_set))
    return word

def generate_M4():
    word = (random.choice(c_set) + random.choice(v4_set)
            + random.choice(c_set) + random.choice(v_set)
            + random.choice(c_set) + random.choice(v_set)
            + random.choice(c_set) + random.choice(v_set)) 
    return word

nw = 20
ew = "."
if True:
    print()
    for iw in range(nw):
        word = generate_M1()
        print(word + ew)

if True:
    print()
    for iw in range(nw):
        word = generate_M2()
        print(word + ew)
        
if True:
    print()
    for iw in range(nw):
        word = generate_M3()
        print(word + ew)

if True:
    print()
    for iw in range(nw):
        word = generate_M4()
        print(word + ew)

np = 40
nw_list = [1,1,2,3,5,8]
print()
for ip in range(np):

    phrase = ""
    broken_phrase = "" 

    for iw in range(random.choice(nw_list)):

        word_type = random.choice(weighted_word_types)
        
        if word_type == M1:
            word = generate_M1()

        elif word_type == M2:
            word = generate_M2()

        elif word_type == M3:
            word = generate_M3()

        elif word_type == M4:
            word = generate_M4()
        else:
            raise("unexpected word_type")

        phrase += word + " "
        broken_phrase += word + "; " + word + "; "

    #print
    print(phrase + ".")
    #print(phrase + ".")
    #print(broken_phrase)

