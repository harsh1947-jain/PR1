package main

import (
	"fmt"
	"sync"
)

func main() {
	// Initialize a pool of resources (e.g., buffers)
	resourcePool := sync.Pool{
		New: func() interface{} {
			fmt.Println("Allocating new resource")
			return new(string)
		},
	}

	// 1. Get a resource
	res1 := resourcePool.Get().(*string)
	*res1 = "Resource 1 usage"
	fmt.Println(*res1)

	// 2. Put the resource back to be reused
	resourcePool.Put(res1)

	// 3. Get again - this will reuse the previous resource
	res2 := resourcePool.Get().(*string)
	fmt.Println("Reuse:", *res2)
}
