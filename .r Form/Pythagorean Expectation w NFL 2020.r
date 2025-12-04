##Document 1: Pythagorean Expectation w NFL 2020

#Defining variables for calculations 
team <- c("Arizona Cardinals", "Atlanta Falcons", "Carolina Panthers", 
          "Chicago Bears", "Dallas Cowboys", "Detroit Lions", 
          "Green Bay Packers", "Los Angeles Rams", "Minnesota Vikings", 
          "New Orleans Saints", "New York Giants", "Philadephia Eagles", 
          "San Francisco Fourty-Niners", "Seattle Seahawks", 
          "Tampa Bay Buccaneers", "Washington Football Team", 
          "Baltimore Ravens", "Buffalo Bills", "Cincinnati Bengals", 
          "Cleveland Browns", "Denver Broncos", "Houston Texans", 
          "Indianapolis Colts", "Jacksonville Jaguars", "Kansas City Chiefs", 
          "Las Vegas Raiders", "Los Angeles Chargers", 
          "Miami Dolphins", "New England Patriots", "New York Jets", 
          "Pittsburgh Steelers", "Tennessee Titans")

abbr <- c("ARI", "ATL", "CAR", "CHI", "DAL", "DET", "GB", "LAR", "MIN", "NO", 
          "NYG", "PHI", "SF", "SEA", "TB", "WFT", "BAL", "BUF", "CIN", "CLE",
          "DEN", "HOU", "IND", "JAX", "KC", "LV", "LAC", "MIA", "NE", "NYJ",
          "PIT", "TEN")

realWins <- c(8, 4, 5, 8, 6, 5, 13, 10, 7, 12, 6, 4, 6, 12, 11, 7, 11, 13, 4, 
              11,5, 4, 11, 1, 14, 8, 7, 10, 7, 2, 12, 11)
  
pointsFor <- c(410, 396, 350, 372, 395, 377, 509, 372, 430, 482, 280, 334, 376, 
               459, 492, 335, 468, 501, 311, 408, 323, 384, 451, 306, 473, 434, 
               384, 404, 326, 243, 416, 491)

pointsAgainst <- c(367, 414, 402, 370, 473, 519, 369, 296, 475, 337, 357, 418, 
                   390, 371, 355, 329, 303, 375, 424, 419, 446, 464, 362, 492, 
                   362, 478, 426, 338, 353, 457, 312, 439)

seqTeams <- seq(1:32)

#Using defined variables to create new data
PyWins <- c((pointsFor^2.37)/(pointsFor^2.37 + pointsAgainst^2.37)*16)

diff <- c(realWins - PyWins)

NFLDiff <- data.frame(team, diff)

#Plotting the difference between the real wins and Pythagorean wins. 
windowsFonts(A = windowsFont("Times New Roman"))
plot(diff, pch = 20, col = "red", main = "Residual Plot on Accuracy of 
     Pythagorean Wins in 2020", xlab = "Index (refer to NFLTotal Dataframe)",
     ylab = "Residual Difference", family = "A")

abline(h = 0, lty = 2, col = "blue")

#The bar plot helps mark the distance between the residual midline and the point.
barplot(diff, width = 1, cex.names = 0.35, cex.axis = 0.5, 
        names.arg = seqTeams, main = "Barplot on the Accuracy of Predictions",
        col = "red", family = "A")

#Other info to help understanding 
NFLTotal <- data.frame(team, abbr, pointsFor, pointsAgainst, realWins, PyWins, 
                       diff)

diffAbs <- abs(diff)
mean(diffAbs)
median(diffAbs)
mean(range(diffAbs))

accuracyNFL <- mean(mean(diffAbs) + median(diffAbs) + mean(range(diffAbs)))/3
rangeaccNFL <- accuracyNFL * 2 
cat(accuracyNFL)
cat(rangeaccNFL)

