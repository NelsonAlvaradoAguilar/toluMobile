function PromotionCard({ promotion }) {
  return (
    <article className="card">
      <h3 style={{ marginTop: 0 }}>{promotion.title}</h3>
      <p>{promotion.description}</p>
      {promotion.image_url && <a href={promotion.image_url} target="_blank" rel="noreferrer">View image</a>}
    </article>
  );
}

export default PromotionCard;
