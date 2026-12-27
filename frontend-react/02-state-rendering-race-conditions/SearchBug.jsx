import { useEffect, useState } from "react";
import { find } from "./api.js";

export default function SearchBug() {
  const [text, setText] = useState("");
  const [found, setFound] = useState([]);

  useEffect(() => {
    if (!text) return;
    find(text).then((list) => setFound(list));
  }, [text]);

  return (
    <>
      <input
        aria-label="Pizza"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <ul>
        {found.map((name) => <li key={name}>{name}</li>)}
      </ul>
    </>
  );
}
