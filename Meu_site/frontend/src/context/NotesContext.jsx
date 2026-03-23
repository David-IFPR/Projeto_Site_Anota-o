import React, { createContext, useState, useEffect, useContext } from 'react';
import axios from 'axios';
import AuthContext from './AuthContext';

const NotesContext = createContext();

export const NotesProvider = ({ children }) => {
  const [notes, setNotes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const { token } = useContext(AuthContext);

  useEffect(() => {
    if (token) {
      fetchNotes();
    }
  }, [token]);

  const fetchNotes = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.get('http://127.0.0.1:8000/api/notes/');
      setNotes(response.data);
    } catch (error) {
      console.error('Failed to fetch notes', error);
      setError('Failed to load notes');
    } finally {
      setLoading(false);
    }
  };

  const addNote = async (note) => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.post('http://127.0.0.1:8000/api/notes/', note);
      setNotes([...notes, response.data]);
    } catch (error) {
      console.error('Failed to add note', error);
      setError('Failed to add note');
    } finally {
      setLoading(false);
    }
  };

  const updateNote = async (id, updatedNote) => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.put(`http://127.0.0.1:8000/api/notes/${id}/`, updatedNote);
      setNotes(notes.map(note => note.id === id ? response.data : note));
    } catch (error) {
      console.error('Failed to update note', error);
      setError('Failed to update note');
    } finally {
      setLoading(false);
    }
  };

  const deleteNote = async (id) => {
    setLoading(true);
    setError(null);
    try {
      await axios.delete(`http://127.0.0.1:8000/api/notes/${id}/`);
      setNotes(notes.filter(note => note.id !== id));
    } catch (error) {
      console.error('Failed to delete note', error);
      setError('Failed to delete note');
    } finally {
      setLoading(false);
    }
  };

  return (
    <NotesContext.Provider value={{ notes, loading, error, fetchNotes, addNote, updateNote, deleteNote }}>
      {children}
    </NotesContext.Provider>
  );
};

export default NotesContext;