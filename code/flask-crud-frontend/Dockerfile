# Use a lightweight Nginx image
FROM nginx:stable-alpine

# Install gettext for envsubst
RUN apk add --no-cache gettext

# Change Nginx default configuration to listen on port 8080
# instead of 80 (since non-root users cannot bind to port 80)
RUN sed -i 's/listen \(.*\) 80;/listen 8080;/' /etc/nginx/conf.d/default.conf

# Set up permissions for Nginx to run as a non-root user
# We need to give the 'nginx' user write access to its own cache, run, and log files
RUN chown -R nginx:nginx /usr/share/nginx/html && \
    chmod -R 755 /usr/share/nginx/html && \
    chown -R nginx:nginx /var/cache/nginx /var/log/nginx /etc/nginx/conf.d && \
    touch /var/run/nginx.pid && \
    chown -R nginx:nginx /var/run/nginx.pid

# Copy frontend files
COPY --chown=nginx:nginx index.html /usr/share/nginx/html
COPY --chown=nginx:nginx style.css /usr/share/nginx/html
COPY --chown=nginx:nginx script.js /usr/share/nginx/html
COPY --chown=nginx:nginx config.js.template /usr/share/nginx/html

# Copy the entrypoint script and make it executable
COPY --chown=nginx:nginx entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Switch to the non-root user 'nginx' (built into the alpine image)
USER nginx

# Expose port 8080
EXPOSE 8080

# Run the entrypoint script
ENTRYPOINT ["/entrypoint.sh"]
