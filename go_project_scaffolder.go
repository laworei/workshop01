package main

import (
	"fmt"
	"os"
)

var folder_structure = []string{
	"cmd/server",
	"internal/api",
	"internal/domain",
	"internal/repository",
	"pkg",
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Usage: go run go_project_scaffolder.go <project_name>")
		return
	}
	project := os.Args[1]

	for _, path := range folder_structure {
		os.MkdirAll(fmt.Sprintf("%s/%s", project, path), os.ModePerm)
	}
	fmt.Println("Project scaffolder created:", project)

}
