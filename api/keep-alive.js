// api/keep-alive.js
// Endpoint per mantenere attivo il database Supabase
// Viene chiamato automaticamente da cron-job.org ogni settimana

import { createClient } from '@supabase/supabase-js';

export default async function handler(req, res) {
  // Permetti solo richieste GET
  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // Inizializza Supabase
    const supabase = createClient(
      process.env.VITE_SUPABASE_URL,
      process.env.VITE_SUPABASE_ANON_KEY
    );

    // Ping semplice: leggi i partecipanti
    const { data, error } = await supabase
      .from('participants')
      .select('id')
      .limit(1);

    if (error) {
      console.error('Errore ping Supabase:', error);
      return res.status(500).json({ 
        success: false, 
        error: error.message,
        timestamp: new Date().toISOString()
      });
    }

    console.log('Keep-alive ping riuscito:', new Date().toISOString());
    
    return res.status(200).json({ 
      success: true, 
      message: 'Database attivo',
      timestamp: new Date().toISOString(),
      participants: data?.length || 0
    });

  } catch (error) {
    console.error('Errore keep-alive:', error);
    return res.status(500).json({ 
      success: false, 
      error: error.message,
      timestamp: new Date().toISOString()
    });
  }
}
