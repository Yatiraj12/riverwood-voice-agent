const chatBox = document.getElementById("chatBox")
const sendBtn = document.getElementById("sendBtn")
const textInput = document.getElementById("textInput")
const micBtn = document.getElementById("micBtn")
const stopBtn = document.getElementById("stopBtn")

let mediaRecorder = null
let audioChunks = []
let audioPlayer = null
let isRecording = false
let stream = null

sendBtn.onclick = sendText


function stopCurrentVoice(){
if(audioPlayer){
audioPlayer.pause()
audioPlayer.currentTime = 0
}
}


async function sendText(){

stopCurrentVoice()

const text = textInput.value

if(!text) return

addMessage("user", text)

textInput.value = ""

/* language selector update */
const language = document.getElementById("languageSelect").value

const response = await fetch("/chat",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
user_id:"web_user",
message:text,
language:language
})
})

const data = await response.json()

typeBotMessage(data.answer)

playVoice(data.audio_url)

}


function addMessage(sender,text){

const div = document.createElement("div")

div.className = sender==="user" ? "user-message" : "bot-message"

div.innerText = text

chatBox.appendChild(div)

chatBox.scrollTop = chatBox.scrollHeight

}


/* AI typing animation */

function typeBotMessage(text){

const div = document.createElement("div")

div.className="bot-message"

chatBox.appendChild(div)

let i = 0

function typing(){

if(i < text.length){

div.innerHTML += text.charAt(i)

i++

setTimeout(typing,20)

chatBox.scrollTop = chatBox.scrollHeight

}

}

typing()

}


function playVoice(audio){

if(!audio) return

audioPlayer = new Audio("/"+audio)

audioPlayer.play()

}


/* ---------- MIC TOGGLE RECORDING ---------- */

micBtn.onclick = async () => {

stopCurrentVoice()

/* STOP RECORDING */
if(isRecording && mediaRecorder && mediaRecorder.state === "recording"){

mediaRecorder.stop()

micBtn.classList.remove("mic-recording")

isRecording = false

if(stream){
stream.getTracks().forEach(track => track.stop())
}

return
}

/* START RECORDING */
try{

stream = await navigator.mediaDevices.getUserMedia({audio:true})

mediaRecorder = new MediaRecorder(stream)

audioChunks = []

mediaRecorder.ondataavailable = e=>{
audioChunks.push(e.data)
}

mediaRecorder.onstop = sendVoice

mediaRecorder.start()

isRecording = true

micBtn.classList.add("mic-recording")

}catch(err){

console.error("Mic error:",err)

}

}


/* STOP BUTTON */

stopBtn.onclick = ()=>{

if(isRecording && mediaRecorder){

mediaRecorder.stop()

micBtn.classList.remove("mic-recording")

isRecording = false

if(stream){
stream.getTracks().forEach(track => track.stop())
}

}

stopCurrentVoice()

}


/* SEND VOICE TO API */

async function sendVoice(){

micBtn.classList.remove("mic-recording")

const blob = new Blob(audioChunks,{type:"audio/webm"})

const formData = new FormData()

/* language selector update */
const language = document.getElementById("languageSelect").value

formData.append("audio",blob,"voice.webm")
formData.append("language",language)

const response = await fetch("/voice?user_id=web_user",{
method:"POST",
body:formData
})

const data = await response.json()

addMessage("user",data.transcription)

typeBotMessage(data.answer)

playVoice(data.audio_url)

}