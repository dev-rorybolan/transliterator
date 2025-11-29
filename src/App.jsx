import './assets/App.css'
import './assets/style.css'
import {  useState } from "react";

function App() {
    const [text, setText] = useState("");
    const [imgPath, setImgPath] = useState("");
    const [name, setName] = useState("");
    const handleChange = (e) => {
        setText(e.target.value);
    }
    const handleNameChange = (e) => {

        setName(e.target.value);
    }
    const handleSubmit = (e) => {
        e.preventDefault();
        const params = new URLSearchParams({ cmd: `python script.py "${text}" "${name}"` });
        fetch(`http://localhost:3001/run-command?${params.toString()}`)
            .then(res => res.text())
            .then(console.log)
            .then(() => setImgPath(`/out/${name.endsWith("png") ? name : name + ".png"}`))
            .then(() => {
                setText("");
                setName("");
            })
            .catch(err => console.error(err));

    }







    return (

    <>
        <form onSubmit={handleSubmit}>
        <div className="flex flex-col p-5 gap-5">
            <input className={"border border-gray-200 rounded-2xl p-3"} type={"text"} placeholder={"Enter text to transliterate..."} onChange={handleChange}  value={text} />

            <input className={"border border-gray-200 rounded-2xl p-3"} type={"text"} placeholder={"Enter file name"} onChange={handleNameChange} value={name} />

            <button className={"border border-gray-200 rounded-2xl p-3"}>Generate image</button>
        </div>
        </form>
            {imgPath && <div className={"flex flex-col items-center justify-center bg-gray-200  p-3 rounded-2xl"}><img src={imgPath} alt="" height={150} /> </div>}

    </>
  )
}

export default App
