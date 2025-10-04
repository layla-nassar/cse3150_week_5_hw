CXX := g++
CXXFLAGS := -std=c++20 -Wall -Wextra -pedantic -O2 -Iinclude

SRC := src/fraction.cpp
MAIN := main.cpp
BIN := main

all: $(BIN)

$(BIN): $(SRC) $(MAIN)
	$(CXX) $(CXXFLAGS) $(SRC) $(MAIN) -o $(BIN)

clean:
	rm -f $(BIN)
