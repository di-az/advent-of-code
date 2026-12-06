package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
)

func part2() {
	file, err := os.Open("input.txt")
	if err != nil {
		return
	}
	defer file.Close()

	total_distance := 0

	r := bufio.NewReader(file)

	counter := make(map[byte]int)

	// Parse input into a counter
	for {
		ch, err := r.ReadByte()
		if err == io.EOF {
			break
		}
		if err != nil {
			fmt.Println("Error:", err)
			break
		}
		if ch == '\n' || ch == '\r' {
			continue
		}
		counter[ch]++
	}

	// Calculate distance with counter
	total_distance += counter['r'] * 6
	total_distance += 5
	total_distance += (counter['v'] - 1) * 6
	total_distance += 5
	total_distance += (counter['b'] - 1) * 6
	total_distance += 5
	total_distance += (counter['g'] - 1) * 6
	total_distance += 5
	total_distance += (counter['y'] - 1) * 6
	total_distance += 5
	total_distance += (counter['o'] - 1) * 6

	fmt.Println("Total distance:", total_distance)
}

func part1() {
	file, err := os.Open("input.txt")
	if err != nil {
		return
	}
	defer file.Close()

	// path := "roygbv"
	path := [6]byte{'r', 'o', 'y', 'g', 'b', 'v'}
	steps := 0
	total_distance := 0
	cur_pos := 0

	r := bufio.NewReader(file)

	for {
		steps++
		ch, err := r.ReadByte()
		if err == io.EOF {
			break
		}
		if err != nil {
			fmt.Println("Error:", err)
			break
		}
		if ch == '\n' || ch == '\r' {
			continue
		}

		target := 0

		for i, color := range path {
			if color == ch {
				target = i
				break
			}
		}

		step_distance := (target - cur_pos + 6) % 6

		if step_distance == 0 {
			step_distance = 6
		}

		total_distance += step_distance
		cur_pos = target
	}

	fmt.Println("Total distance:", total_distance)
}

func main() {
	fmt.Println("Part 1 Solution")
	part1()
	fmt.Println("\nPart 2 Solution")
	part2()
}
