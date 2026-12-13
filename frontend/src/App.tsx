
import { useQuery } from '@tanstack/react-query'
import { fetchCategories } from './services/api'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import { Link } from '@tanstack/react-router'

function App() {

  const {data} = useQuery({
    queryKey: ['categories'],
    queryFn: fetchCategories,
  });

  return (
    <>
      <section id="center">
        <div className="hero">
          <img src={heroImg} className="base" width="170" height="179" alt="" />
          <img src={reactLogo} className="framework" alt="React logo" />
          <img src={viteLogo} className="vite" alt="Vite logo" />
        </div>
        <div>
          <h1>Menu</h1>
        </div>
        <nav className="menu">
          <ul>
            {data?.categories?.map((cat: string) => (<li key={cat}>
                <Link to={`/${cat}`} params={{category: cat}}>
                  {cat}
                </Link>
              </li>))}
            <li>
            </li>
          </ul>
        </nav>
      </section>
    </>
  )
}

export default App
