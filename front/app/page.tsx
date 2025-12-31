"use client";

import { useState } from "react";
import apiClient from "./lib/apiClient";
import { Commande } from "./lib/commande";

export default function Home() {
  const [commandes, setCommandes] = useState<Commande[]>([]);
  // // const [error, setError] = useState<string | null>(null);

  // const getchCommandes = async () => {
  //   try {
  //     const response = await apiClient.get<Commande[]>("commande/");
  //     setCommandes(response.data);
  //   } catch (error) {}

  return (
    <div className="max-w-4xl mx-auto p-6">
      <h1 className=" text-black text-2xl font-bold ">Liste des commandes</h1>
    </div>
  );
}
