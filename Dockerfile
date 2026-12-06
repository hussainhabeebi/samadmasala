FROM nginx:alpine

COPY index.html robots.txt sitemap.xml *.jpg *.png *.webp /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
