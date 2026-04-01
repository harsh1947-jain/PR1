package main

import (
	"fmt"
	"sync"
	"time"
)

// Job represents a unit of work
type Job struct {
	id       int
	duration time.Duration
}

// Result represents the outcome of a job
type Result struct {
	jobID   int
	success bool
}

// worker processes jobs from the jobs channel
func worker(id int, jobs <-chan Job, results chan<- Result, wg *sync.WaitGroup) {
	defer wg.Done()
	for job := range jobs {
		fmt.Printf("Worker %d starting job %d\n", id, job.id)
		time.Sleep(job.duration) // Simulate work
		fmt.Printf("Worker %d finished job %d\n", id, job.id)
		results <- Result{jobID: job.id, success: true}
	}
}

func main() {
	const numJobs = 5
	const numWorkers = 3

	jobs := make(chan Job, numJobs)
	results := make(chan Result, numJobs)
	var wg sync.WaitGroup

	// 1. Start workers
	for w := 1; w <= numWorkers; w++ {
		wg.Add(1)
		go worker(w, jobs, results, &wg)
	}

	// 2. Send jobs to the pool
	for j := 1; j <= numJobs; j++ {
		jobs <- Job{id: j, duration: time.Second}
	}
	close(jobs)

	// 3. Wait for all workers in a separate goroutine
	go func() {
		wg.Wait()
		close(results)
	}()

	// 4. Collect results
	for res := range results {
		fmt.Printf("Job %d completed: %v\n", res.jobID, res.success)
	}
}
