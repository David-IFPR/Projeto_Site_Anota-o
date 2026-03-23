import React, { useState, useContext } from 'react';
import NotesContext from '../context/NotesContext';

const NoteCard = ({ note }) => {
  const [isExpanded, setIsExpanded] = useState(false);
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState(note.title);
  const [content, setContent] = useState(note.content);
  const [isDeleting, setIsDeleting] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const { updateNote, deleteNote, loading } = useContext(NotesContext);

  const handleSave = async () => {
    if (title.trim() && content.trim()) {
      setIsSaving(true);
      try {
        await updateNote(note.id, { title, content });
        setIsEditing(false);
      } finally {
        setIsSaving(false);
      }
    }
  };

  const handleDelete = async () => {
    if (window.confirm('Tem certeza que deseja deletar esta nota? Esta ação não pode ser desfeita.')) {
      setIsDeleting(true);
      try {
        await deleteNote(note.id);
      } finally {
        setIsDeleting(false);
      }
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <div className="note-card">
      {isEditing ? (
        <div>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="Título da nota"
            style={{ marginBottom: '0.75rem' }}
          />
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            placeholder="Conteúdo da nota"
            style={{ minHeight: '150px' }}
          />
          <div className="btn-group">
            <button 
              onClick={handleSave} 
              className="btn btn-success" 
              disabled={isSaving || loading}
            >
              {isSaving ? '🔄 Salvando...' : '✓ Salvar'}
            </button>
            <button 
              onClick={() => {
                setIsEditing(false);
                setTitle(note.title);
                setContent(note.content);
              }} 
              className="btn"
              style={{
                background: 'linear-gradient(135deg, #94a3b8, #64748b)',
                boxShadow: '0 4px 12px rgba(148, 163, 184, 0.3)'
              }}
              disabled={isSaving}
            >
              ✕ Cancelar
            </button>
          </div>
        </div>
      ) : (
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', gap: '1rem' }}>
            <div style={{ flex: 1 }}>
              <h3 style={{ marginBottom: '0.5rem', wordBreak: 'break-word' }}>
                {note.title}
              </h3>
              <small style={{ 
                opacity: 0.7, 
                fontSize: '0.8rem',
                display: 'block',
                marginBottom: '0.75rem'
              }}>
                📅 {formatDate(note.created_at)}
              </small>
            </div>
          </div>

          <div
            className="note-content"
            style={{
              maxHeight: isExpanded ? '500px' : '0',
              overflow: 'hidden',
              transition: 'max-height 0.4s cubic-bezier(0.23, 1, 0.320, 1), opacity 0.3s ease',
              opacity: isExpanded ? 1 : 0
            }}
          >
            <p style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word', lineHeight: '1.6' }}>
              {note.content}
            </p>
          </div>

          {/* Show preview if not expanded */}
          {!isExpanded && (
            <p style={{
              color: 'rgba(30, 41, 59, 0.6)',
              fontSize: '0.9rem',
              marginBottom: '1rem',
              whiteSpace: 'nowrap',
              overflow: 'hidden',
              textOverflow: 'ellipsis',
              lineHeight: '1.4'
            }}>
              {note.content.substring(0, 100)}
              {note.content.length > 100 ? '...' : ''}
            </p>
          )}

          <div className="btn-group">
            <button 
              onClick={() => setIsExpanded(!isExpanded)} 
              className="btn"
              style={{ flex: 1 }}
            >
              {isExpanded ? '▲ Recolher' : '▼ Expandir'}
            </button>
            <button 
              onClick={() => setIsEditing(true)} 
              className="btn"
              style={{ flex: 1 }}
            >
              ✎ Editar
            </button>
            <button 
              onClick={handleDelete} 
              className="btn btn-danger"
              disabled={isDeleting || loading}
              style={{ flex: 1 }}
            >
              {isDeleting ? '🔄 Deletando...' : '🗑 Deletar'}
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default NoteCard;