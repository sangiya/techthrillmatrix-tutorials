import { useEffect, useState } from "react";
import { find } from "./api.js";

export default function Search() {
  const [text, setText] = useState("");
  const [found, setFound] = useState([]);

  useEffect(() => {
    if (!text) return;
    let old = false;
    find(text).then((list) => {
      if (!old) setFound(list);
    });
    return () => { old = true; };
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
