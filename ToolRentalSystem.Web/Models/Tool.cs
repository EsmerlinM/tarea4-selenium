using System.ComponentModel.DataAnnotations;

namespace ToolRentalSystem.Web.Models;

public class Tool
{
    public int Id { get; set; }

    [Required(ErrorMessage = "El nombre es obligatorio")]
    [StringLength(50, MinimumLength = 3, ErrorMessage = "El nombre debe tener entre 3 y 50 caracteres")]
    public string Name { get; set; } = string.Empty;

    [Required(ErrorMessage = "La descripción es obligatoria")]
    [StringLength(200, ErrorMessage = "La descripción no puede superar 200 caracteres")]
    public string Description { get; set; } = string.Empty;

    [Range(typeof(decimal), "1", "10000", ErrorMessage = "El precio debe estar entre 1 y 10000", ParseLimitsInInvariantCulture = true, ConvertValueInInvariantCulture = true)]
    public decimal PricePerDay { get; set; }

    public bool IsAvailable { get; set; }
}
