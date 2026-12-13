import { useParams } from '@tanstack/react-router';
import React from 'react'

function Category() {
  const {category} = useParams({from: '/$category'});
  return (
    <div>Category === {category}</div>
  )
}

export default Category;