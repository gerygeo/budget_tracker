--create category
CREATE TABLE public.category
(
    id serial NOT NULL,
    name character varying NOT NULL,
    description character varying,
    deleted boolean NOT NULL DEFAULT false,
    created_by smallint NOT NULL,
    created_date date NOT NULL,
    updated_by smallint NOT NULL,
    updated_date date NOT NULL,
    PRIMARY KEY (id)
);

ALTER TABLE IF EXISTS public.category
    OWNER to postgres;


-- Create items
CREATE TABLE public.item
(
    id serial NOT NULL,
    name character varying NOT NULL,
    description character varying,
    price numeric NOT NULL,
    date date NOT NULL,
    category_id smallint,
    recurring_id smallint,
    deleted boolean NOT NULL DEFAULT false,
    created_by smallint NOT NULL,
    created_date date NOT NULL,
    updated_by smallint NOT NULL,
    updated_date date NOT NULL,
    PRIMARY KEY (id),
    CONSTRAINT fk_category FOREIGN KEY (category_id)
        REFERENCES public.category (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION
        NOT VALID
);

ALTER TABLE IF EXISTS public.item
    OWNER to postgres;


--create users
CREATE TABLE public.user
(
    id serial NOT NULL,
    username character varying NOT NULL,
    password character varying NOT NULL,
    deleted boolean NOT NULL DEFAULT false,
    created_by smallint NOT NULL,
    created_date date NOT NULL,
    updated_by smallint NOT NULL,
    updated_date date NOT NULL,
    PRIMARY KEY (id)
);

ALTER TABLE IF EXISTS public.user
    OWNER to postgres;

--create item-tags rel
CREATE TABLE public.itemTag
(
    item_id serial NOT NULL,
    tag character varying NOT NULL,
    PRIMARY KEY (item_id, tag),
    CONSTRAINT fk_item FOREIGN KEY (item_id)
        REFERENCES public.item (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE NO ACTION
        NOT VALID
);

ALTER TABLE IF EXISTS public.itemTag
    OWNER to postgres;


--create budget
CREATE TABLE public.budget
(
    id serial NOT NULL,
    type character varying NOT NULL,
    amount numeric NOT NULL,
    start_date date NOT NULL,
    end_date date NOT NULL,
    deleted boolean NOT NULL DEFAULT false,
    created_by smallint NOT NULL,
    created_date date NOT NULL,
    updated_by smallint NOT NULL,
    updated_date date NOT NULL,
    PRIMARY KEY (id)
);

ALTER TABLE IF EXISTS public.budget
    OWNER to postgres;
