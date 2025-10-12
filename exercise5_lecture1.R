
#Exercise Lecture 1

##Exercise 5 R script

# Load the built-in mtcars dataset
data(mtcars)



# View the first few rows to check
head(mtcars)

# 1. Compute the average mpg by number of cylinders
# Using aggregate()
avg_mpg <- aggregate(mpg ~ cyl, data = mtcars, FUN = mean)
print(avg_mpg)

# Or using dplyr (if you prefer tidyverse)
# library(dplyr)
# avg_mpg <- mtcars %>%
#   group_by(cyl) %>%
#   summarise(avg_mpg = mean(mpg))
# print(avg_mpg)

# 2. Make a scatterplot of mpg vs hp
plot(mtcars$hp, mtcars$mpg,
     xlab = "Horsepower (hp)",
     ylab = "Miles per Gallon (mpg)",
     main = "Scatterplot of mpg vs hp",
     pch = 19, col = "blue")