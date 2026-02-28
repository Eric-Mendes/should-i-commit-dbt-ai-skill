import json
import subprocess
from collections import defaultdict
import os
import sys

def get_modified_files():
    """Get the list of modified files from git status."""
    git_status_output = subprocess.check_output(['git', 'status', '--porcelain']).decode('utf-8')
    modified_files = []
    for line in git_status_output.strip().split('\n'):
        if line.startswith('??'):
            continue
        modified_files.append(line.split()[1])
    return modified_files

def parse_manifest():
    """Parse the dbt manifest.json file."""
    if not os.path.exists('target/manifest.json'):
        print("Error: manifest.json not found. Please run 'dbt compile' or 'dbt run'.")
        sys.exit(1)

    manifest_mtime = os.path.getmtime('target/manifest.json')
    for root, _, files in os.walk('models'):
        for file in files:
            if file.endswith('.sql'):
                model_path = os.path.join(root, file)
                if os.path.getmtime(model_path) > manifest_mtime:
                    print(f"Warning: {model_path} has been modified more recently than manifest.json.")
                    print("Please run 'dbt compile' or 'dbt run' to update the manifest.")
                    sys.exit(1)

    with open('target/manifest.json', 'r') as f:
        manifest = json.load(f)
    return manifest

def build_lineage(manifest):
    """Build the data lineage from the manifest."""
    nodes = manifest['nodes']
    lineage = defaultdict(list)
    for key, value in nodes.items():
        if value['resource_type'] == 'model':
            for parent in value['depends_on']['nodes']:
                lineage[parent].append(key)
    return lineage

def is_continuous(lineage, manifest, modified_files):
    """Check if the modified files form a continuous branch."""
    modified_nodes = set()
    for file_path in modified_files:
        model_name = file_path.split('/')[-1].replace('.sql', '')
        # This is a simplification. In a real project, you'd need a more robust
        # way to map file paths to model names.
        for key, value in manifest['nodes'].items():
            if value['name'] == model_name:
                modified_nodes.add(key)
                break

    if not modified_nodes:
        return True, []

    # Check if all modified nodes are connected
    # This is a simplified check. A more robust implementation would involve
    # traversing the graph.
    for node in modified_nodes:
        parents = set(manifest['nodes'][node]['depends_on']['nodes'])
        children = set(lineage[node])
        if not (parents & modified_nodes) and not (children & modified_nodes):
            # This node is not connected to any other modified node
            if len(modified_nodes) > 1:
                return False, [manifest['nodes'][node]['path']]


    return True, []


if __name__ == '__main__':
    modified_files = get_modified_files()
    manifest = parse_manifest()
    lineage = build_lineage(manifest)

    is_continuous, problematic_files = is_continuous(lineage, manifest, modified_files)

    if is_continuous:
        print("It's OK to commit.")
    else:
        print("The following files should be in a separate commit:")
        for file_path in problematic_files:
            print(f"- {file_path}")