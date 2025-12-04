##Document 1: Pythagorean Expectation w NFL 2020 (Python Variation)


#*** IMPORTANT ***
'''
    #*Modules Needed
        - Pandas (used to create a dataframe)
        - Matplotlib (used to create plots)

    #*Recommended Extensions (for VSCode users):
        - Better Comments (makes comments with "*" highlighted)
        - Bracket Pair Colorizer 2 (differentiates bracket pairings with different colors)
'''

#*Defining variables for calculations 
team = ["Arizona Cardinals", "Atlanta Falcons", "Carolina Panthers", 
        "Chicago Bears", "Dallas Cowboys", "Detroit Lions", 
        "Green Bay Packers", "Los Angeles Rams", "Minnesota Vikings", 
        "New Orleans Saints", "New York Giants", "Philadephia Eagles", 
        "San Francisco Fourty-Niners", "Seattle Seahawks", 
        "Tampa Bay Buccaneers", "Washington Redskins", 
        "Baltimore Ravens", "Buffalo Bills", "Cincinnati Bengals", 
        "Cleveland Browns", "Denver Broncos", "Houston Texans", 
        "Indianapolis Colts", "Jacksonville Jaguars", "Kansas City Chiefs", 
        "Oakland Raiders", "Los Angeles Chargers", 
        "Miami Dolphins", "New England Patriots", "New York Jets", 
        "Pittsburgh Steelers", "Tennessee Titans"]

abbr = ["ARI", "ATL", "CAR", "CHI", "DAL", "DET", "GB", "LAR", "MIN", "NO", 
         "NYG", "PHI", "SF", "SEA", "TB", "WSH", "BAL", "BUF", "CIN", "CLE",
         "DEN", "HOU", "IND", "JAX", "KC", "OAK", "LAC", "MIA", "NE", "NYJ",
         "PIT", "TEN"]

realWins = [8, 4, 5, 8, 6, 5, 13, 10, 7, 12, 6, 4, 6, 12, 11, 7, 11, 13, 4, 
            11,5, 4, 11, 1, 14, 8, 7, 10, 7, 2, 12, 11]
  
pointsFor = [410, 396, 350, 372, 395, 377, 509, 372, 430, 482, 280, 334, 376, 
             459, 492, 335, 468, 501, 311, 408, 323, 384, 451, 306, 473, 434, 
             384, 404, 326, 243, 416, 491]

pointsAgainst = [367, 414, 402, 370, 473, 519, 369, 296, 475, 337, 357, 418, 
                 390, 371, 355, 329, 303, 375, 424, 419, 446, 464, 362, 492, 
                 362, 478, 426, 338, 353, 457, 312, 439]

seqTeams = list(range(1, 33))

#*Using defined variables to create data 
expFor = []
expAgainst = []
expDeno = []
PyWins = []

for i in range(32):
    expFor.append(pointsFor[i] ** 2.37)

for i in range(32):
    expAgainst.append(pointsAgainst[i] ** 2.37)

for i in range(32):
    expDeno.append(expFor[i] + expAgainst[i]) #denominator of the Pythagorean Expectation equation 

for i in range(32):
    PyWins.append(expFor[i] / expDeno[i] * 16)

print(PyWins)
diff = []

for i in range(32):
    diff.append(realWins[i] - PyWins[i])

print(diff)

#*Create a dataframe with all the calculated variables 
import pandas as pd

data2020 = {
    "Index": seqTeams,
    "Team" : team, 
    "Abbreviation" : abbr,
    "Points For" : pointsFor,
    "Points Against" : pointsAgainst,
    "Real Wins" : realWins,
    "Pythagorean Wins" : PyWins,
    "Difference" : diff
} 

NFLTotal = pd.DataFrame(data2020)
print(NFLTotal)

#*Plotting the difference between the real wins and Pythagorean wins 
import matplotlib.pyplot as plt 

plt.rcParams["font.family"] = "Times New Roman"
plt.scatter(seqTeams, diff, color = "r")
plt.title("Residual Plot on Accuracy of Pythagorean Expectation 2020")
plt.xlabel("Index(refer to NFLTotal Dataframe)")
plt.ylabel("Residual Difference")

plt.axhline(y = 0, color = "b", linestyle = "dashed")
plt.show()

