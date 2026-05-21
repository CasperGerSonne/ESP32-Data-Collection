document.addEventListener("DOMContentLoaded", () => {
    updateFileList()
})

updateFileList = async () => {
    console
    response = await fetch("/getFiles")
    const information = await response.json();
    
    const fileList = document.getElementById('fileselect');
    fileList.innerHTML = '';
    
    information['files'].forEach(file => {
        const option = document.createElement('option');
        option.value = file;
        option.textContent = file;
        fileList.appendChild(option);
    });

}

async function toggleRecording() {
    
    const fileName = document.getElementById('fileName').value.trim();
    const frequency = document.getElementById('frequency').value;

    if (!fileName) {
        alert('Please enter a file name.');
        return;
    }

    try {
        const response = await fetch(`/toggle?file=${encodeURIComponent(fileName)}&freq=${frequency}`);

        const information = await response.json();
    
        let isRecording = information['is_recording'];

        let infoMessage = information['message'];

      
        const pmessage = document.getElementById('message');
        
        pmessage.textContent = infoMessage;

        const button = document.getElementById('recordButton');
        button.textContent = isRecording ? 'Stop Recording' : 'Start Recording';

        button.classList.toggle('stop', isRecording);
        updateFileList()

            
    } catch (error) {
        console.error("Error while toggling recording:", error);
    }
}