const formData = new FormData()
formData.append("texto", question)
formData.append("imagen", imageFile)

const response = await fetch("http://localhost:8000/consultar", {
  method: "POST",
  body: formData,
})

const data = await response.json()
