import { useCategories } from '../../queries'
import { Link } from '@tanstack/react-router';

function Catalog() {

  const {data} = useCategories();

  return (
    <div>
      <h1>Catalog:</h1>
      <ul>
        {data?.categories?.map((cat: string) => (<li key={cat}>
          <Link to={`/${cat}`} params={{category: cat}}>
            {cat}
          </Link>
        </li>))}
      </ul>
    </div>
  )
}

export default Catalog