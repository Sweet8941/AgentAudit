package main

import (
	"os"
	"os/exec"
)

func main() {
	_ = exec.Command(os.Args[1]).Run()
}
