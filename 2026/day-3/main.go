package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
)

func part_1() {
	file, err := os.Open("input.txt")
	if err != nil {
		return
	}
	defer file.Close()

	r := bufio.NewReader(file)
	trees := [][]byte{}

	// Parse input into slice
	for {
		line, _, err := r.ReadLine()
		if err == io.EOF {
			break
		}
		if err != nil {
			fmt.Println("Error:", err)
			break
		}

		new_line := []byte{}
		for _, ch := range line {
			if ch == '\n' || ch == '\r' {
				break
			}
			new_line = append(new_line, ch)
		}
		trees = append(trees, new_line)

	}

	squares := 0
	w := len(trees[0])
	h := len(trees)

	// Check for squares using a dx distance
	for i := range w {
		for j := range h {
			if trees[i][j] == '#' {
				dx := 1
				for i+dx < w && j+dx < h {
					if trees[i][j+dx] == '#' &&
						trees[i+dx][j] == '#' &&
						trees[i+dx][j+dx] == '#' {
						squares++
					}
					dx++
				}
			}
		}
	}

	fmt.Println(squares)
}

func main() {
	part_1()
}
