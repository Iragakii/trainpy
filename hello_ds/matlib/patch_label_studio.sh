# patch_label_studio.ps1
$ContainerName = "label-studio"
$SDKPath = "$PWD\label_studio_sdk"
$ImageName = "heartexlabs/label-studio:latest"
$Port = 8080

Write-Host "Step 1: Copy label_studio_sdk from container to host..."
docker cp "$ContainerName:/label-studio/.venv/lib/python3.12/site-packages/label_studio_sdk" $SDKPath

Write-Host "Step 2: Apply patch to io.py"
$IOFile = "$SDKPath\src\label_studio_sdk\_extensions\label_studio_tools\core\utils\io.py"
if (Test-Path $IOFile) {
    Write-Host "Please manually apply your PR patch in $IOFile"
    Read-Host "Press Enter when done..."
} else {
    Write-Host "Error: io.py not found at $IOFile"
    exit
}

Write-Host "Step 3: Stop and remove current container..."
docker stop $ContainerName
docker rm $ContainerName

Write-Host "Step 4: Run new container with patched SDK..."
docker run -d --name $ContainerName `
    -p $Port:8080 `
    -v "$SDKPath:/label-studio/.venv/lib/python3.12/site-packages/label_studio_sdk" `
    $ImageName label-studio

Write-Host "Step 5: Verify patched SDK inside container..."
docker exec -it $ContainerName powershell -Command "python3 -c 'import label_studio_sdk; print(label_studio_sdk.__file__)'"

Write-Host "✅ Done! You can now export local storage files correctly."
