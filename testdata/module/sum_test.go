package module

import "testing"

func TestSum(t *testing.T) {
	if got := Sum([]int{1, 2}); got != 3 {
		t.Errorf("got %d", got)
	}
}

func BenchmarkSum(b *testing.B) {
	for b.Loop() {
		Sum([]int{1, 2})
	}
}
