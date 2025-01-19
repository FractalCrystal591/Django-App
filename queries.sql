select "shopapp_product"."id",
       "shopapp_product"."name",
       "shopapp_product"."description",
       "shopapp_product"."price",
       "shopapp_product"."discount",
       "shopapp_product"."created_at",
       "shopapp_product"."archived",
       "shopapp_product"."preview",
       "shopapp_product"."created_by_id"
from "shopapp_product"
where not "shopapp_product"."archived"
order by "shopapp_product"."name" asc, "shopapp_product"."price" asc;

select "shopapp_product"."id",
       "shopapp_product"."name",
       "shopapp_product"."description",
       "shopapp_product"."price",
       "shopapp_product"."discount",
       "shopapp_product"."created_at",
       "shopapp_product"."archived",
       "shopapp_product"."preview",
       "shopapp_product"."created_by_id"
from "shopapp_product"
where "shopapp_product"."id" = 6
limit 21; args=(6,); alias=default
select "shopapp_productimage"."id",
       "shopapp_productimage"."product_id",
       "shopapp_productimage"."image",
       "shopapp_productimage"."description"
from "shopapp_productimage"
where "shopapp_productimage"."product_id"
in (6); args=(6,);
alias=default

select "dlango_session"."session_key", "django_session"."session_data", "django_session"."expire_date" from "django_session" where ("django_session"."expire_date" > '2025-01-07 16:04:38.633549' and "django_session"."session_key" = 'n27owjds6simcy1szdo0lgotgnmvb3eb') limit 21; args=('2025-01-07 16:04:38.633549', 'n27owjds6simcy1szdo0lgotgnmvb3eb'); alias=default
select "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" from "auth_user" where "auth_user"."id" = 1 limit 21; args=(1,); alias=default
select "shopapp_order"."id", "shopapp_order"."delivery_address", "shopapp_order"."promocode", "shopapp_order"."created_at", "shopapp_order"."user_id", "shopapp_order"."receipt" from "shopapp_order"; args=(); alias=default
select "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" from "auth_user" where "auth_user"."id" = 1 limit 21; args=(1,); alias=default
select "shopapp_product"."id", "shopapp_product"."name", "shopapp_product"."description", "shopapp_product"."price", "shopapp_product"."discount", "shopapp_product"."created_at", "shopapp_product"."archived", "shopapp_product"."preview", "shopapp_product"."created_by_id" from "shopapp_product" inner join "shopapp_order_products" on ("shopapp_product"."id" = "shopapp_order_products"."product_id") where "shopapp_order_products"."order_id" = 3 order by "shopapp_product"."name" asc, "shopapp_product"."price" asc; args=(3,); alias=default
select "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" from "auth_user" where "auth_user"."id" = 1 limit 21; args=(1,); alias=default
select "shopapp_product"."id", "shopapp_product"."name", "shopapp_product"."description", "shopapp_product"."price", "shopapp_product"."discount", "shopapp_product"."created_at", "shopapp_product"."archived", "shopapp_product"."preview", "shopapp_product"."created_by_id" from "shopapp_product" inner join "shopapp_order_products" on ("shopapp_product"."id" = "shopapp_order_products"."product_id") where "shopapp_order_products"."order_id" = 4 order by "shopapp_product"."name" asc, "shopapp_product"."price" asc; args=(4,); alias=default

