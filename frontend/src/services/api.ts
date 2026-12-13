import axios from 'axios';


const instance = axios.create({
  baseURL: 'http://127.0.0.1:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

export const fetchCategories = async () => {
  try {
    const response = await instance.get('/categories');
    return response.data;
  } catch (error) {
    console.error('Error fetching categories:', error);
  }
}

export const fetchCategory = async (category: string) => {
  try {
    const response = await instance.get(`/categories/${category}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching category:', error)
  }
}