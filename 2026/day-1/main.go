package main

import (
	"bufio"
	"fmt"
	"os"
	"slices"
	"strconv"
)

type kv struct {
	key   int
	count int
}

func main() {
	file, err := os.Open("input.txt")
	if err != nil {
		return
	}
	defer file.Close()

	r := bufio.NewReader(file)
	freq := make(map[int]int)

	// Save values into a map
	for {
		line, _, err := r.ReadLine()
		if len(line) > 0 {
			n, err := strconv.Atoi(string(line))
			if err != nil {
				fmt.Println("Error")
				break
			}
			freq[n] = freq[n] + 1

		}
		if err != nil {
			break
		}
	}

	// Top 3 entries by value
	entries := make([]kv, 0, len(freq))
	for k, v := range freq {
		entries = append(entries, kv{key: k, count: v})
	}

	slices.SortFunc(entries, func(a, b kv) int {
		if a.count != b.count {
			return b.count - a.count
		}
		return a.key - b.key
	})

	topN := min(3, len(entries))
	top3 := entries[:topN]
	result_top := 1
	for _, kv := range top3 {
		result_top *= kv.key
	}

	// Bottom 3 entries by value
	lastStart := max(0, len(entries)-3)
	last3 := slices.Clone(entries[lastStart:])
	result_last := 1
	for _, kv := range last3 {
		result_last *= kv.key
	}

	fmt.Println(top3, '=', result_top)
	fmt.Println(last3, '=', result_last)
}
