# sportsR - A Comprehensive Collection of Sports and Athletics Datasets
# Version 0.1.0
# Copyright (C) 2026 Renzo Caceres Rossi
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

# atp_matches_2019

library(testthat)

# Test 1: Check that the object is a data.frame and has 36 columns
test_that("atp_matches_2019 is a data.frame with 36 columns", {
  expect_s3_class(atp_matches_2019, "data.frame")
  expect_equal(ncol(atp_matches_2019), 36)
  expect_equal(length(atp_matches_2019), 36)
})

# Test 2: Check the number of rows
test_that("atp_matches_2019 has 2610 rows", {
  expect_equal(nrow(atp_matches_2019), 2610)
})

# Test 3: Validate column names
test_that("atp_matches_2019 has correct column names", {
  expect_named(
    atp_matches_2019,
    c("ATP", "Location", "Tournament", "Date", "Series", "Court", "Surface",
      "Round", "Best.of", "Winner", "Loser", "WRank", "LRank", "WPts",
      "LPts", "W1", "L1", "W2", "L2", "W3", "L3", "W4", "L4", "W5", "L5",
      "Wsets", "Lsets", "Comment", "B365W", "B365L", "PSW", "PSL",
      "MaxW", "MaxL", "AvgW", "AvgL")
  )
})

# Test 4: Check data types
test_that("atp_matches_2019 has correct data types", {
  expect_type(atp_matches_2019$ATP, "integer")
  expect_type(atp_matches_2019$Location, "character")
  expect_type(atp_matches_2019$Tournament, "character")
  expect_type(atp_matches_2019$Date, "character")
  expect_type(atp_matches_2019$Series, "character")
  expect_type(atp_matches_2019$Court, "character")
  expect_type(atp_matches_2019$Surface, "character")
  expect_type(atp_matches_2019$Round, "character")
  expect_type(atp_matches_2019$Best.of, "integer")
  expect_type(atp_matches_2019$Winner, "character")
  expect_type(atp_matches_2019$Loser, "character")
  expect_type(atp_matches_2019$WRank, "character")
  expect_type(atp_matches_2019$LRank, "character")
  expect_type(atp_matches_2019$WPts, "character")
  expect_type(atp_matches_2019$LPts, "character")
  expect_type(atp_matches_2019$W1, "integer")
  expect_type(atp_matches_2019$L1, "integer")
  expect_type(atp_matches_2019$W2, "integer")
  expect_type(atp_matches_2019$L2, "integer")
  expect_type(atp_matches_2019$W3, "integer")
  expect_type(atp_matches_2019$L3, "integer")
  expect_type(atp_matches_2019$W4, "integer")
  expect_type(atp_matches_2019$L4, "integer")
  expect_type(atp_matches_2019$W5, "integer")
  expect_type(atp_matches_2019$L5, "integer")
  expect_type(atp_matches_2019$Wsets, "integer")
  expect_type(atp_matches_2019$Lsets, "integer")
  expect_type(atp_matches_2019$Comment, "character")
  expect_type(atp_matches_2019$B365W, "double")
  expect_type(atp_matches_2019$B365L, "double")
  expect_type(atp_matches_2019$PSW, "double")
  expect_type(atp_matches_2019$PSL, "double")
  expect_type(atp_matches_2019$MaxW, "double")
  expect_type(atp_matches_2019$MaxL, "double")
  expect_type(atp_matches_2019$AvgW, "double")
  expect_type(atp_matches_2019$AvgL, "double")
})
