FROM nginx:alpine

COPY index.html robots.txt sitemap.xml /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
