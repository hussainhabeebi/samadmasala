FROM nginx:alpine

COPY index.html robots.txt sitemap.xml *.jpg *.png *.webp /usr/share/nginx/html/
COPY recipes/ /usr/share/nginx/html/recipes/
COPY js/ /usr/share/nginx/html/js/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
