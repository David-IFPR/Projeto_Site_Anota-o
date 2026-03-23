import React, { useState, useContext } from 'react';
import NotesContext from '../context/NotesContext';
import NoteForm from '../components/NoteForm';
import NoteCard from '../components/NoteCard';

const Dashboard = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [showForm, setShowForm] = useState(false);
  const { notes, loading, error } = useContext(NotesContext);

  const filteredNotes = notes.filter(note =>
    note.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    note.content.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="container">
      <h2>Minhas Anotações</h2>

      {/* Search Bar */}
      <div className="search-wrapper">
        <div className="search-input-group">
          <input
            type="text"
            placeholder="🔍 Buscar notas pelo título ou conteúdo..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </div>

      {/* Add Note Form or Button */}
      {showForm ? (
        <div>
          <NoteForm onClose={() => setShowForm(false)} />
        </div>
      ) : (
        <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
          <button 
            onClick={() => setShowForm(true)} 
            className="btn btn-success"
            style={{ 
              padding: '0.875rem 2rem',
              fontSize: '1rem'
            }}
          >
            ✨ Adicionar Nova Nota
          </button>
        </div>
      )}

      {/* Error and Loading States */}
      {error && <p className="error">❌ {error}</p>}
      {loading && (
        <div style={{ textAlign: 'center', padding: '2rem' }}>
          <div className="loading"></div>
          <p style={{ marginTop: '1rem', color: 'rgba(255,255,255,0.7)' }}>Carregando notas...</p>
        </div>
      )}

      {/* Notes Grid */}
      {filteredNotes.length === 0 && !loading ? (
        <div style={{ 
          textAlign: 'center', 
          padding: '3rem 1rem',
          color: 'rgba(255,255,255,0.8)'
        }}>
          <p style={{ fontSize: '1.1rem', marginBottom: '1rem' }}>
            {searchTerm ? '😕 Nenhuma nota encontrada' : '📝 Nenhuma nota criada ainda'}
          </p>
          {!searchTerm && (
            <p style={{ fontSize: '0.95rem', opacity: 0.8 }}>
              Clique em "Adicionar Nova Nota" para começar!
            </p>
          )}
        </div>
      ) : (
        <div className="grid">
          {filteredNotes.map(note => (
            <NoteCard key={note.id} note={note} />
          ))}
        </div>
      )}

      {/* Results Count */}
      {searchTerm && filteredNotes.length > 0 && (
        <p style={{ 
          textAlign: 'center', 
          color: 'rgba(255,255,255,0.7)',
          marginTop: '1.5rem',
          fontSize: '0.9rem'
        }}>
          Mostrando {filteredNotes.length} de {notes.length} nota(s)
        </p>
      )}
    </div>
  );
};

export default Dashboard;