import { createRootRoute, createRoute, createRouter, Outlet } from '@tanstack/react-router';
import App from '../App';
import Category from '../components/Category/Category';
import Catalog from '../components/Catalog/Catalog';


const rootRoute = createRootRoute({
  component: () => (
    <>
      <App />
      <Outlet />
    </>)
})

const homePage = createRoute({
  getParentRoute: () => rootRoute,
  path: '/',
  component: () => <h1>Home Page</h1>
});

const catalogPage = createRoute({
  getParentRoute: () => rootRoute,
  path: '/catalog',
  component: Catalog,
});

const categoryRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/$category',
  component: Category,
});

const aboutRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/about',
  component: () => <div>About</div>,
});

const contactsRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/contacts',
  component: () => <div>Contacts</div>,
});

const routeTree = rootRoute.addChildren([
  homePage,
  categoryRoute,
  aboutRoute,
  contactsRoute,
  catalogPage,
])

export const router = createRouter({routeTree}) ;