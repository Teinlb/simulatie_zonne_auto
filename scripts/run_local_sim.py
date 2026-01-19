"""Command-line interface for the solar car simulation."""
import argparse
from backend.config import config
from backend.core import Simulation

def main():
    """Run the simulation from command line arguments."""
    parser = argparse.ArgumentParser(description="Solar Car Range Simulator")
    
    # Basic parameters
    parser.add_argument("--profile", choices=["tesla_model_3", "nissan_leaf", "lightyear_0", "stella_vie", "nuna_race"],
                       help="Load a predefined configuration profile")
    parser.add_argument("--speed", type=float,
                       help="Target speed in km/h")
    parser.add_argument("--slope", type=float,
                       help="Road slope in degrees")
    parser.add_argument("--battery", type=float,
                       help="Initial battery charge in percentage")
    
    # Environment parameters
    parser.add_argument("--solar", type=float,
                       help="Solar irradiance in W/m²")
    parser.add_argument("--temp", type=float,
                       help="Ambient temperature in °C")
    parser.add_argument("--wind-speed", type=float,
                       help="Wind speed in m/s")
    parser.add_argument("--wind-dir", type=float,
                       help="Wind direction in degrees")
    
    # Output options
    parser.add_argument("--plot", action="store_true",
                       help="Show plots of the simulation results")
    
    args = parser.parse_args()
    
    # Load profile if specified
    if args.profile:
        config.load_profile(args.profile)
    
    # Update configuration with command line parameters
    params = {}
    if args.speed is not None:
        params["target_speed_kmh"] = args.speed
    if args.slope is not None:
        params["slope_deg"] = args.slope
    if args.battery is not None:
        params["initial_charge_pct"] = args.battery
    if args.solar is not None:
        params["solar_irradiance_w_m2"] = args.solar
    if args.temp is not None:
        params["ambient_temperature_c"] = args.temp
    if args.wind_speed is not None:
        params["wind_speed_ms"] = args.wind_speed
    if args.wind_dir is not None:
        params["wind_direction_deg"] = args.wind_dir
    
    if params:
        config.update(params)
    
    # Run simulation
    sim = Simulation()
    results = sim.run()
    
    # Print results
    total_km = results.total_distance_m / 1000.0
    print(f"\nSimulation Results:")
    print(f"Total distance: {total_km:.1f} km")
    print(f"Simulation time: {results.times_s[-1]/3600:.1f} hours")
    print(f"Final battery: {(results.battery_wh[-1]/config.get_config()['battery_capacity_wh'])*100:.1f}%")
    print(f"Average speed: {(total_km/(results.times_s[-1]/3600)):.1f} km/h")
    print(f"Average consumption: {sum(results.consumption_w)/len(results.consumption_w)/1000:.2f} kW")
    print(f"Average solar input: {sum(results.solar_w)/len(results.solar_w)/1000:.2f} kW")
    
    # Show plots if requested
    if args.plot:
        results.plot()

if __name__ == "__main__":
    main()