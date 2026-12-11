// Package runner is the shared az-cn-go-validor entry point for module repos.
//
// Module repos no longer need their own tests/ Go module: the validate
// workflow compiles this package into a test binary and runs it from the
// root of the module checkout, so validor finds ./examples and reads the
// module name from that repo's git remote.
package runner

import (
	"testing"

	"github.com/cloudnationhq/az-cn-go-validor"
)

func TestApplyNoError(t *testing.T) {
	validor.TestApplyNoError(t)
}

func TestApplyAllParallel(t *testing.T) {
	validor.TestApplyAllParallel(t)
}

func TestApplyAllSequential(t *testing.T) {
	validor.TestApplyAllSequential(t)
}

func TestApplyAllLocal(t *testing.T) {
	validor.TestApplyAllLocal(t)
}
