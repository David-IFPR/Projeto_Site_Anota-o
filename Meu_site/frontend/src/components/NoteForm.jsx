import React, { useState, useContext } from 'react';
import NotesContext from '../context/NotesContext';

const NoteForm = ({ onClose }) => {
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const { addNote } = useContext(NotesContext);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (title.trim() && content.trim()) {
      setIsSubmitting(true);
      try {
        await addNote({ title, content });
        setTitle('');
        setContent('');
        if (onClose) {
          onClose();
        }
      } finally {
        setIsSubmitting(false);
      }
    }
  };

  return (
    <form onSubmit={handleSubmit} className="note-form">
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        marginBottom: '1.5rem'
      }}>
        <h3 style={{ margin: 0, color: 'var(--text-light)' }} className="note-form-title">✨ Criar Nova Nota</h3>
        {onClose && (
          <button 
            type="button" 
            onClick={onClose}
            style={{
              background: 'none',
              border: 'none',
              fontSize: '1.5rem',
              cursor: 'pointer',
              opacity: 0.6,
              transition: 'opacity 0.3s ease',
              padding: 0
            }}
            onMouseEnter={(e) => e.target.style.opacity = '1'}
            onMouseLeave={(e) => e.target.style.opacity = '0.6'}
          >
            ✕
          </button>
        )}
      </div>

      <div className="form-group">
        <label htmlFor="note-title">Título</label>
        <input
          id="note-title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Digite o título da nota..."
          required
          disabled={isSubmitting}
        />
      </div>

      <div className="form-group">
        <label htmlFor="note-content">Conteúdo</label>
        <textarea
          id="note-content"
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Digite o conteúdo detalhado da nota..."
          required
          disabled={isSubmitting}
        />
      </div>

      <div className="btn-group">
        <button 
          type="submit" 
          className="btn btn-success"
          disabled={isSubmitting || !title.trim() || !content.trim()}
        >
          {isSubmitting ? '🔄 Salvando...' : '✓ Adicionar Nota'}
        </button>
        {onClose && (
          <button 
            type="button"
            onClick={onClose}
            className="btn"
            style={{
              background: 'linear-gradient(135deg, #94a3b8, #64748b)',
              boxShadow: '0 4px 12px rgba(148, 163, 184, 0.3)'
            }}
            disabled={isSubmitting}
          >
            ✕ Cancelar
          </button>
        )}
      </div>
    </form>
  );
};

export default NoteForm;