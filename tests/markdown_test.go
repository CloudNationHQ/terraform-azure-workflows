package main

import (
	"github.com/cloudnationhq/az-cn-go-markparsr"
	"testing"
)

var readmeProviderPrefixes = []string{"azurerm_", "random_", "tls_", "azuread_", "time_", "azapi_", "databricks_"}

func TestReadmeValidation(t *testing.T) {

	// Use functional options pattern
	validator, err := markparsr.NewReadmeValidator(
		markparsr.WithAdditionalSections("Goals",
			"Features", "Contributors", "Testing", "Notes", "References"),
		markparsr.WithAdditionalFiles("CONTRIBUTING.md", "TESTING.md",
			"CODE_OF_CONDUCT.md", "SECURITY.md", "GOALS.md"),
		markparsr.WithProviderPrefixes(readmeProviderPrefixes...),
	)

	if err != nil {
		t.Fatalf("Failed to create validator: %v", err)
	}

	errors := validator.Validate()
	if len(errors) > 0 {
		for _, err := range errors {
			t.Errorf("Validation error: %v", err)
		}
	}
}

func TestDatabricksReadmeResources(t *testing.T) {
	readme := `## Resources

- [databricks_cluster.cluster](https://registry.terraform.io/providers/databricks/databricks/latest/docs/resources/cluster) (resource)
- [databricks_node_type.node](https://registry.terraform.io/providers/databricks/databricks/latest/docs/data-sources/node_type) (data source)
`
	content := markparsr.NewMarkdownContent(readme, markparsr.FormatDocument, readmeProviderPrefixes)
	resources, dataSources, err := content.ExtractResourcesAndDataSources()
	if err != nil {
		t.Fatal(err)
	}
	if len(resources) == 0 || resources[0] != "databricks_cluster.cluster" {
		t.Fatalf("Databricks resource not recognized: %v", resources)
	}
	if len(dataSources) == 0 || dataSources[0] != "databricks_node_type.node" {
		t.Fatalf("Databricks data source not recognized: %v", dataSources)
	}
}
