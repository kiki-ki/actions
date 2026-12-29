package module

func Sum(values []int) int {
	total := 0
	for _, v := range values {
		total += v
	}
	return total
}

func Untested() int { return 1 }
