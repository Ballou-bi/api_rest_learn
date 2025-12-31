export interface Commande {
  id: number;
  client: {
    id: number;
    nom: string;
    email?: string;
  };
  parfum: {
    id: number;
    nom: string;
    prix: number;
  };
  quantite: number;
  date_commande: string;
  total?: number;
}
